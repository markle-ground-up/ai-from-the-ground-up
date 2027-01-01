# SPDX-License-Identifier: MIT
## @file AI_Chapter_25_Validation.py
# @brief AI from the Ground Up - Chapter 25.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""AI from the Ground Up | Chapter 25 local verification.
Run with Python 3.14 on Windows. No libraries are installed by this script.
It starts independent processes using the existing virtual environment interpreters.
"""
from __future__ import annotations
import argparse
import hashlib
import importlib
import importlib.metadata
import json
import os
from pathlib import Path
import platform
import statistics
import subprocess
import sys
import time

# Only packages this benchmark imports. (An earlier version also listed
# pandas/Matplotlib/seaborn/ipykernel; seaborn was absent from the torch
# environment and was recorded as a failed import that nothing acted on.)
REQUIRED = ("numpy", "scikit-learn", "threadpoolctl")
IMPORT_NAMES = {"scikit-learn": "sklearn"}
TARGET = "3.14.11"

## @brief Record installed package versions and the pip check result for one framework environment.
#  @param backend  "torch" or "tensorflow".
#  @return Dict of package versions and pip check output.
def package_check(backend):
    result = {}
    for dist in REQUIRED + (("keras",) if backend == "tensorflow" else ()):
        try:
            version = importlib.metadata.version(dist)
            importlib.import_module(IMPORT_NAMES.get(dist, dist))
            result[dist] = {"version": version, "import": "passed"}
        except Exception as exc:
            result[dist] = {"import": "failed", "reason": str(exc)}
    proc = subprocess.run([sys.executable, "-m", "pip", "check"],
                          capture_output=True, text=True)
    return {"packages": result, "pip_check": proc.stdout.strip() or proc.stderr.strip(),
            "pip_check_exit_code": proc.returncode}

## @brief Train the reference network in one framework with a fixed thread count.
#  @param backend  "numpy", "torch" or "tensorflow".
#  @param threads  Number of threads.
#  @param quick    True for a short run.
#  @return Dict of results.
def worker(backend, threads, quick):
    # Set backend thread controls before loading numerical libraries.
    for name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
                 "TF_NUM_INTRAOP_THREADS"):
        os.environ[name] = str(threads)
    os.environ["TF_NUM_INTEROP_THREADS"] = "1"
    import numpy as np
    from threadpoolctl import threadpool_limits, threadpool_info
    if backend == "torch":
        import torch as lib
        lib.set_num_threads(threads)
        lib.set_num_interop_threads(1)
        version = lib.__version__
        reported = {"intra": lib.get_num_threads(), "inter": lib.get_num_interop_threads()}
        make = lambda x: lib.tensor(x, dtype=lib.float64, device="cpu")
        multiply = lambda a,b: a @ b
        to_numpy = lambda x: x.detach().cpu().numpy()
    elif backend == "tensorflow":
        import tensorflow as lib
        lib.config.set_visible_devices([], "GPU")
        lib.config.threading.set_intra_op_parallelism_threads(threads)
        lib.config.threading.set_inter_op_parallelism_threads(1)
        lib.config.experimental.set_synchronous_execution(True)
        version = lib.__version__
        reported = {"intra": lib.config.threading.get_intra_op_parallelism_threads(),
                    "inter": lib.config.threading.get_inter_op_parallelism_threads()}
        make = lambda x: lib.constant(x, dtype=lib.float64)
        multiply = lib.matmul
        to_numpy = lambda x: x.numpy()
    else:
        lib = np
        version = np.__version__
        reported = {}
        make = lambda x: x
        multiply = np.matmul
        to_numpy = np.asarray

    environment = package_check(backend) if threads == 1 else None
    with threadpool_limits(limits=threads, user_api="blas"):
        pools = [{"api": p.get("internal_api"), "threads": p.get("num_threads"),
                  "version": p.get("version")} for p in threadpool_info()
                 if p.get("user_api") == "blas"]
        rng = np.random.default_rng(3425)
        sizes = (64,128) if quick else (128,512,1024)
        a = make(np.array([[1,2],[3,4]], dtype=np.float64))
        assert np.array_equal(to_numpy(multiply(a,a)), [[7,10],[15,22]])
        matrix = []
        for n in sizes:
            x = rng.normal(size=(n,n)); y = rng.normal(size=(n,n))
            reference = x @ y
            a,b = make(x),make(y)
            for _ in range(2): z = multiply(a,b)
            times = []
            for _ in range(5 if quick else 9):
                start = time.perf_counter_ns()
                z = multiply(a,b)
                stop = time.perf_counter_ns()
                times.append((stop-start)/1e6)
            result = to_numpy(z)
            err = float(np.max(np.abs(result-reference)))
            matrix.append({"n": n, "median_ms": statistics.median(times),
                           "min_ms": min(times), "max_ms": max(times),
                           "max_abs_error": err,
                           "close_to_numpy": bool(np.allclose(result,reference,rtol=1e-10,atol=1e-10)),
                           "minimum_three_array_bytes": 3*n*n*8})
        out = {"backend": backend, "version": version, "python": platform.python_version(),
               "numpy": np.__version__, "threads_requested": threads,
               "framework_thread_settings": reported, "blas_pools": pools,
               "matrix": matrix, "matrix_known_answer_passed": True}
        if threads == 1:
            out["environment"] = environment
            out["training"] = train(backend, lib, np, quick)
        return out

## @brief Train the reference network and evaluate it on all three splits.
#  @param backend  Framework name.
#  @param lib      Imported framework module.
#  @param np       NumPy module.
#  @param quick    True for a short run.
#  @return Dict of settings, split sizes and metrics.
def train(backend, lib, np, quick):
    from sklearn.datasets import load_digits
    from sklearn.model_selection import train_test_split
    X,y = load_digits(return_X_y=True)
    X = X.astype(np.float64)/16
    y = y.astype(np.int64)
    dev,test = train_test_split(np.arange(len(y)),test_size=.2,stratify=y,random_state=42)
    tr,val = train_test_split(dev,test_size=.25,stratify=y[dev],random_state=42)
    rng=np.random.default_rng(25)
    initial=[rng.normal(0,np.sqrt(2/64),(64,32)),np.zeros(32),
             rng.normal(0,np.sqrt(2/32),(32,10)),np.zeros(10)]
    x=X[tr]; target=y[tr]
    steps=10 if quick else 300
    lr=.25
    ## @brief Calculate loss and accuracy for a set of rows.
    #  @param ids  Row indices.
    #  @param p    Network parameters.
    #  @return Dict with loss and accuracy.
    def evaluate(ids,p):
        a,b,w,c=p
        z=np.maximum(X[ids]@a+b,0)@w+c
        m=z.max(axis=1)
        loss=np.mean(m+np.log(np.exp(z-m[:,None]).sum(1))-z[np.arange(len(ids)),y[ids]])
        return {"loss":float(loss),"accuracy":float(np.mean(z.argmax(1)==y[ids]))}
    ## @brief Calculate the network gradients with NumPy.
    #  @param p  Network parameters.
    #  @return List of gradients.
    def numpy_gradient(p):
        a,b,w,c=p
        h=np.maximum(x@a+b,0); z=h@w+c
        q=np.exp(z-z.max(1,keepdims=True)); q/=q.sum(1,keepdims=True)
        q[np.arange(len(tr)),target]-=1; q/=len(tr)
        dh=(q@w.T)*(h>0)
        return [x.T@dh, dh.sum(0), h.T@q, q.sum(0)]
    analytical=numpy_gradient(initial)
    # Scalar finite difference checks a single initial weight.
    i=np.unravel_index(np.argmax(np.abs(analytical[0])),analytical[0].shape); plus=[p.copy() for p in initial]; minus=[p.copy() for p in initial]
    eps=1e-5; plus[0][i]+=eps; minus[0][i]-=eps
    numerical=(evaluate(tr,plus)["loss"]-evaluate(tr,minus)["loss"])/(2*eps)

    ## @brief Create the gradient, update and parameter functions for the selected framework.
    #  @return Tuple (grad, step, get_parameters) functions.
    def build():
        if backend=="numpy":
            p=[v.copy() for v in initial]
            ## @brief Return the current gradients as NumPy arrays.
            #  @return List of arrays.
            def grad(): return numpy_gradient(p)
            ## @brief Apply one optimizer update.
            def step():
                g=grad()
                for a,b in zip(p,g): a-=lr*b
            return grad,step,lambda:[v.copy() for v in p]
        if backend=="torch":
            p=[lib.tensor(v,dtype=lib.float64,requires_grad=True) for v in initial]
            a,b,w,c=p; tx=lib.tensor(x,dtype=lib.float64); ty=lib.tensor(target,dtype=lib.long)
            opt=lib.optim.SGD(p,lr=lr)
            ## @brief Return the current gradients as NumPy arrays.
            #  @return List of arrays.
            def grad():
                opt.zero_grad()
                loss=lib.nn.functional.cross_entropy(lib.relu(tx@a+b)@w+c,ty)
                loss.backward()
                return [v.grad.detach().numpy().copy() for v in p]
            ## @brief Apply one optimizer update.
            def step():
                opt.zero_grad()
                lib.nn.functional.cross_entropy(lib.relu(tx@a+b)@w+c,ty).backward()
                opt.step()
            return grad,step,lambda:[v.detach().numpy().copy() for v in p]
        p=[lib.Variable(v,dtype=lib.float64) for v in initial]
        a,b,w,c=p; tx=lib.constant(x,dtype=lib.float64); ty=lib.constant(target,dtype=lib.int64)
        opt=lib.keras.optimizers.SGD(learning_rate=lr)
        ## @brief Calculate the gradients with a TensorFlow gradient tape.
        #  @return List of gradient tensors.
        def gradients():
            with lib.GradientTape() as tape:
                z=lib.nn.relu(tx@a+b)@w+c
                loss=lib.reduce_mean(lib.nn.sparse_softmax_cross_entropy_with_logits(labels=ty,logits=z))
            return tape.gradient(loss,p)
        ## @brief Return the current gradients as NumPy arrays.
        #  @return List of arrays.
        def grad(): return [v.numpy() for v in gradients()]
        ## @brief Apply one optimizer update.
        def step(): opt.apply_gradients(zip(gradients(),p))
        return grad,step,lambda:[v.numpy() for v in p]
    grad,step,params=build()
    measured=grad()
    gradient_error=max(float(np.max(np.abs(a-b))) for a,b in zip(measured,analytical))
    step() # Untimed warm-up on a disposable model.
    timing=[]
    for _ in range(1 if quick else 3):
        _,step,params=build()
        start=time.perf_counter()
        for t in range(steps): step()
        timing.append(time.perf_counter()-start)
        p=params()
    a,b,w,c=p
    pred=(np.maximum(X[test]@a+b,0)@w+c).argmax(1)
    hash_value=hashlib.sha256()
    for ar in (X,y,tr,val,test):
        ar=np.ascontiguousarray(ar)
        hash_value.update(ar.tobytes())
    return {"steps":steps,"learning_rate":lr,"dtype":"float64","split_sizes":[len(tr),len(val),len(test)],
            "data_and_split_sha256":hash_value.hexdigest(),
            "parameter_count":sum(v.size for v in p),
            "parameter_bytes":sum(v.nbytes for v in p),
            "initial_train_loss":evaluate(tr,initial)["loss"],
            "initial_gradient_max_abs_difference_from_numpy":gradient_error,
            "finite_difference_example":{"weight_index":[int(j) for j in i],"numerical":float(numerical),"analytical":float(analytical[0][i])},
            "training_seconds":timing,"median_training_seconds":statistics.median(timing),
            "train":evaluate(tr,p),"validation":evaluate(val,p),"test":evaluate(test,p),
            "_parameters":np.concatenate([a.ravel() for a in p]).tolist(),"_predictions":pred.tolist()}

## @brief Run the framework comparison in the separate environments (or one worker) and write the JSON report.
def main():
    ap=argparse.ArgumentParser(description=__doc__)
    venv_python = (Path("Scripts")/"python.exe" if os.name == "nt"
                   else Path("bin")/"python")
    ap.add_argument("--torch-python",type=Path,default=Path.home()/".venv-torch"/venv_python)
    ap.add_argument("--tensorflow-python",type=Path,default=Path.home()/".venv-tensorflow"/venv_python)
    ap.add_argument("--numpy-only",action="store_true",help="Developer smoke test using current interpreter only")
    ap.add_argument("--quick",action="store_true",help="Short smoke test, not the book benchmark")
    ap.add_argument("--worker",choices=["numpy","torch","tensorflow"])
    ap.add_argument("--threads",type=int,default=1)
    ap.add_argument("--output",type=Path,default=Path(__file__).resolve().with_name("Chapter25_validation_report.json"))
    args=ap.parse_args()
    if args.worker:
        print(json.dumps(worker(args.worker,args.threads,args.quick),allow_nan=False));return
    try:
        import psutil
        physical=psutil.cpu_count(logical=False)
    except ImportError:
        physical=None
    report={"purpose":"Chapter 25 validation; no packages installed","python_target":TARGET,
            "mode":"quick smoke test" if args.quick else "full benchmark",
            "hardware":{"os":platform.system(),"os_release":platform.release(),
                        "machine":platform.machine(),"processor":platform.processor(),
                        "logical_processors":os.cpu_count(),"physical_cores_if_available":physical},
            "runs":[],"errors":[]}
    backends=[("numpy",Path(sys.executable))] if args.numpy_only else [
        ("numpy",args.torch_python),("torch",args.torch_python),("tensorflow",args.tensorflow_python)]
    for n in (1,min(4,os.cpu_count() or 1)):
        if n==1 and any(r["threads_requested"]==1 for r in report["runs"]): continue
        for backend,exe in backends:
            if not exe.is_file():
                report["errors"].append({"backend":backend,"threads_requested":n,
                                         "error":"Expected virtual environment interpreter not found"})
                continue
            print(f"Running {backend}, requested threads={n} ...",flush=True)
            cmd=[str(exe),str(Path(__file__).resolve()),"--worker",backend,"--threads",str(n)]
            if args.quick: cmd+=["--quick"]
            try:
                p=subprocess.run(cmd,capture_output=True,text=True,timeout=600)
                if p.returncode:
                    report["errors"].append({"backend":backend,"threads_requested":n,"error":(p.stderr or p.stdout)[-4000:]})
                    continue
                run=json.loads(p.stdout.strip().splitlines()[-1])
                report["runs"].append(run)
                print(f"  {run['version']}: matrix test passed",flush=True)
            except (subprocess.TimeoutExpired,ValueError,OSError) as exc:
                report["errors"].append({"backend":backend,"threads_requested":n,"error":str(exc)})
    reference=next((r["training"] for r in report["runs"] if r["backend"]=="numpy" and "training" in r),None)
    for r in report["runs"]:
        if "training" in r:
            t=r["training"]
            if reference:
                t["comparison_to_numpy"]={
                    "same_data_and_split":t["data_and_split_sha256"]==reference["data_and_split_sha256"],
                    "max_parameter_abs_difference":max(abs(a-b) for a,b in zip(t["_parameters"],reference["_parameters"])),
                    "prediction_agreement":sum(a==b for a,b in zip(t["_predictions"],reference["_predictions"]))/len(t["_predictions"])}
    for r in report["runs"]:
        if "training" in r:
            del r["training"]["_parameters"],r["training"]["_predictions"]
    for r in report["runs"]:
        # Added 1 January 2027: matrix results and pip check now feed the errors list too.
        for m in r.get("matrix", []):
            if not m.get("close_to_numpy", True):
                report["errors"].append(
                    {"backend": r["backend"], "threads_requested": r["threads_requested"],
                     "error": f"matrix product for n={m['n']} differs from NumPy (max abs error {m['max_abs_error']})"})
        env = r.get("environment") or {}
        if env.get("pip_check_exit_code", 0) != 0:
            report["errors"].append(
                {"backend": r["backend"], "threads_requested": r["threads_requested"],
                 "error": f"pip check failed: {env.get('pip_check')}"})
        for dist, info in (r.get("environment") or {}).get("packages", {}).items():
            if info.get("import") != "passed":
                report["errors"].append(
                    {"backend": r["backend"], "threads_requested": r["threads_requested"],
                     "error": f"required package {dist} failed to import: {info.get('reason')}"})
        if "training" in r:
            t = r["training"]
            if t["initial_gradient_max_abs_difference_from_numpy"] > 1e-12:
                report["errors"].append(
                    {"backend": r["backend"],
                     "error": "initial gradient disagrees with NumPy"})
            comp = t.get("comparison_to_numpy")
            if comp and (not comp["same_data_and_split"]
                         or comp["max_parameter_abs_difference"] > 1e-9
                         or comp["prediction_agreement"] != 1.0):
                report["errors"].append(
                    {"backend": r["backend"],
                     "error": f"trained model disagrees with NumPy: {comp}"})
    report["target_python_verified"] = (bool(report["runs"])
        and all(r["python"]==TARGET for r in report["runs"])
        and not report["errors"])
    report["interpretation_notes"]=[
        "Thread counts are requested/configured limits, not observed simultaneous utilization or physical core use.",
        "Matrix timings exclude setup, warm-up and conversion back to NumPy; eager CPU operations are synchronous.",
        "Training timings include 300 (or 10 quick-mode) full-batch SGD steps, excluding data and parameter creation; first-step optimizer setup may be included.",
        "Parameter bytes and three-array bytes are lower bounds, not peak process RAM.",
        "The held-out digit split is a reused educational benchmark, not a new independent external test.",
        "Training time is NOT a framework speed ranking: the model has 2,410 parameters, the batch is the full training set, dtype is float64 and execution is eager with no tf.function/torch.compile, mini-batching or GPU, so per-operation dispatch overhead dominates. A TensorFlow/NumPy training-time ratio near 8x on this workload prices dispatch overhead on a toy problem, not framework throughput; compare the large-matrix timings, where arithmetic dominates, before drawing any speed conclusion.",
        "Training is timed at 1 requested thread only (the 4-thread condition covers matrix multiplication only), backends run in fixed NumPy/torch/TensorFlow order, and the two environments use different NumPy/BLAS versions, so backend, library version and run order are confounded in every timing.",
        "Equivalence criteria are asserted/recorded as errors: matrix closeness to NumPy, initial-gradient agreement, trained-parameter agreement, prediction agreement and required-package imports. A report with a non-empty errors list has not passed, whatever target_python_verified says about versions."
    ]
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(f"\nReport saved: {args.output}")
    print(f"{len(report['runs'])} runs, {len(report['errors'])} errors. Share the report for interpretation.")
    return 1 if report["errors"] else 0  # non-zero exit when any check failed (added 1 January 2027)
if __name__=="__main__":
    sys.exit(main())
