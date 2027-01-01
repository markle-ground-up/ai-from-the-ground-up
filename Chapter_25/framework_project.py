# SPDX-License-Identifier: MIT
## @file framework_project.py
# @brief AI from the Ground Up - Chapter 25.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Matched full-batch SGD for NumPy, PyTorch and TensorFlow; optional imports.

Timing warning: this is a 2,410-parameter network trained full-batch in
float64 with eager, per-step Python dispatch. At that scale the elapsed
time mostly prices per-operation dispatch overhead, not framework
throughput, so the three times must not be quoted as a framework speed
ranking. (The author-laptop report's TensorFlow/NumPy training-time
ratio of about 8.2x is exactly this artefact; its 1024x1024 matrix
timings, where real arithmetic dominates, are far closer.) All backends
here use the same requested thread count, an untimed warm-up and the
median of repeated runs. A backend that is not installed is reported
and skipped; no timing is invented for it.
"""
import os
# Cap BLAS/OpenMP threads before NumPy loads, so the default 1-thread
# comparison is matched across backends. threadpool_limits below can
# still raise the BLAS limit when threads > 1 is requested.
for _name in ("OMP_NUM_THREADS", "MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS",
              "TF_NUM_INTRAOP_THREADS"):
    os.environ.setdefault(_name, "1")
os.environ.setdefault("TF_NUM_INTEROP_THREADS", "1")
from contextlib import contextmanager
from pathlib import Path
from statistics import median
from time import perf_counter

import numpy as np
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
HERE = Path(__file__).resolve().parent
PARAMETER_COUNT = 2410

## @brief Limit BLAS threads if threadpoolctl is available.
#  @param threads  Requested thread limit.
@contextmanager
def _blas_limit(threads):
    try:
        from threadpoolctl import threadpool_limits
    except ImportError:
        yield
    else:
        with threadpool_limits(limits=threads, user_api="blas"):
            yield

## @brief Load the digits dataset, scale it and split its indices 60/20/20.
#  @return Tuple (X, y, train, validation and test indices).
def data():
    X, y = load_digits(return_X_y=True)
    X = X.astype(np.float64) / 16
    dev, test = train_test_split(np.arange(len(y)), test_size=.2,
                                 stratify=y, random_state=42)
    tr, val = train_test_split(dev, test_size=.25,
                               stratify=y[dev], random_state=42)
    return X, y, tr, val, test

## @brief Create the initial weights of the 64-32-10 network.
#  @return List [a, b, w, c].
def init():
    r = np.random.default_rng(25)
    return [r.normal(0, np.sqrt(2/64), (64, 32)), np.zeros(32),
            r.normal(0, np.sqrt(2/32), (32, 10)), np.zeros(10)]

## @brief Run the forward pass.
#  @param X  Input rows.
#  @param p  Network parameters.
#  @return Tuple (hidden activations, output scores).
def forward(X, p):
    a, b, w, c = p
    h = np.maximum(X @ a + b, 0)
    return h, h @ w + c

## @brief Calculate cross-entropy loss and accuracy.
#  @param X  Input rows.
#  @param y  Labels.
#  @param p  Network parameters.
#  @return Tuple (loss, accuracy).
def evaluate(X, y, p):
    _, z = forward(X, p)
    m = z.max(1)
    loss = np.mean(m + np.log(np.exp(z - m[:, None]).sum(1))
                   - z[np.arange(len(y)), y])
    return loss, np.mean(z.argmax(1) == y)

## @brief Train once with NumPy gradients (untimed helper).
#  @param dataset  Tuple from data().
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @return Trained parameters.
def _train_numpy_once(dataset, steps, lr):
    X, y, tr, va, te = dataset
    p = init()
    for _ in range(steps):
        h, z = forward(X[tr], p)
        q = np.exp(z - z.max(1, keepdims=True))
        q /= q.sum(1, keepdims=True)
        q[np.arange(len(tr)), y[tr]] -= 1
        q /= len(tr)
        dh = (q @ p[2].T) * (h > 0)
        gs = [X[tr].T @ dh, dh.sum(0), h.T @ q, q.sum(0)]
        p = [a - lr * g for a, g in zip(p, gs)]
    return p

## @brief Train once with PyTorch (untimed helper).
#  @param dataset  Tuple from data().
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @param threads  Requested intra-op thread count.
#  @return Trained parameters as NumPy arrays.
def _train_torch_once(dataset, steps, lr, threads):
    import torch
    torch.set_num_threads(threads)
    try:
        torch.set_num_interop_threads(1)
    except RuntimeError:
        pass  # Already set by an earlier call in this process.
    X, y, tr, va, te = dataset
    a, b, w, c = [torch.tensor(v, dtype=torch.float64, requires_grad=True)
                   for v in init()]
    opt = torch.optim.SGD([a, b, w, c], lr=lr)
    x = torch.tensor(X[tr])
    target = torch.tensor(y[tr], dtype=torch.long)
    for _ in range(steps):
        opt.zero_grad()
        z = torch.relu(x @ a + b) @ w + c
        loss = torch.nn.functional.cross_entropy(z, target)
        loss.backward()
        opt.step()
    return [v.detach().numpy() for v in (a, b, w, c)]

## @brief Train once with TensorFlow (untimed helper).
#  @param dataset  Tuple from data().
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @param threads  Requested intra-op thread count.
#  @return Trained parameters as NumPy arrays.
def _train_tf_once(dataset, steps, lr, threads):
    import tensorflow as tf
    try:
        tf.config.threading.set_intra_op_parallelism_threads(threads)
        tf.config.threading.set_inter_op_parallelism_threads(1)
    except RuntimeError:
        pass  # Runtime already initialised; env vars set the limit.
    X, y, tr, va, te = dataset
    a, b, w, c = [tf.Variable(v, dtype=tf.float64) for v in init()]
    opt = tf.keras.optimizers.SGD(learning_rate=lr)
    x = tf.constant(X[tr])
    target = tf.constant(y[tr])
    for _ in range(steps):
        with tf.GradientTape() as tape:
            z = tf.nn.relu(x @ a + b) @ w + c
            loss = tf.reduce_mean(
                tf.nn.sparse_softmax_cross_entropy_with_logits(
                    labels=target, logits=z))
        ps = [a, b, w, c]
        opt.apply_gradients(zip(tape.gradient(loss, ps), ps))
    return [v.numpy() for v in (a, b, w, c)]

## @brief Time one backend with warm-up and repeated runs.
#  @param which  "numpy", "torch" or "tensorflow".
#  @param dataset  Tuple from data(); loaded once by the caller.
#  @param steps  Number of updates per run.
#  @param lr     Learning rate.
#  @param threads  Requested thread count, matched across backends.
#  @param repeats  Timed runs; the median is the reported time.
#  @return Dict with parameters, all times and the median time.
def timed_train(which, dataset=None, steps=300, lr=.25, threads=1,
                repeats=3):
    if dataset is None:
        dataset = data()
    if which == "numpy":
        once = lambda n: _train_numpy_once(dataset, n, lr)
    elif which == "torch":
        once = lambda n: _train_torch_once(dataset, n, lr, threads)
    elif which == "tensorflow":
        once = lambda n: _train_tf_once(dataset, n, lr, threads)
    else:
        raise ValueError(f"unknown backend: {which!r}")
    with _blas_limit(threads):
        once(min(steps, 10))  # Untimed warm-up on a disposable model.
        times = []
        params = None
        for _ in range(repeats):
            start = perf_counter()
            params = once(steps)
            times.append(perf_counter() - start)
    return {"backend": which, "parameters": params, "times": times,
            "median_seconds": median(times), "threads": threads,
            "repeats": repeats}

## @brief Train the network with NumPy gradients.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @param threads  Requested thread count.
#  @param repeats  Timed runs; the median is reported.
#  @param dataset  Optional tuple from data().
#  @return Tuple (parameters, median training time in seconds).
def train_numpy(steps=300, lr=.25, threads=1, repeats=3, dataset=None):
    result = timed_train("numpy", dataset, steps, lr, threads, repeats)
    return result["parameters"], result["median_seconds"]

## @brief Train the same network with PyTorch.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @param threads  Requested thread count.
#  @param repeats  Timed runs; the median is reported.
#  @param dataset  Optional tuple from data().
#  @return Tuple (parameters, median training time in seconds).
def train_torch(steps=300, lr=.25, threads=1, repeats=3, dataset=None):
    result = timed_train("torch", dataset, steps, lr, threads, repeats)
    return result["parameters"], result["median_seconds"]

## @brief Train the same network with TensorFlow.
#  @param steps  Number of updates.
#  @param lr     Learning rate.
#  @param threads  Requested thread count.
#  @param repeats  Timed runs; the median is reported.
#  @param dataset  Optional tuple from data().
#  @return Tuple (parameters, median training time in seconds).
def train_tf(steps=300, lr=.25, threads=1, repeats=3, dataset=None):
    result = timed_train("tensorflow", dataset, steps, lr, threads, repeats)
    return result["parameters"], result["median_seconds"]

## @brief Train with one framework and print the time and results.
#  A backend that is not installed is reported and skipped, with no
#  timing recorded for it.
#  @param which  "numpy", "torch" or "tensorflow".
#  @param threads  Requested thread count, matched across backends.
#  @param repeats  Timed runs; the median is reported.
#  @param dataset  Optional tuple from data().
#  @return Trained parameters, or None if the backend is unavailable.
def run(which="numpy", threads=1, repeats=3, dataset=None):
    for name, value in (("threads", threads), ("repeats", repeats)):  # checks added 1 January 2027
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise ValueError(f"{name} must be a positive integer")
    if dataset is None:
        dataset = data()
    X, y, tr, va, te = dataset
    try:
        result = timed_train(which, dataset, threads=threads,
                             repeats=repeats)
    except ImportError as exc:
        print(which, "not available in this environment "
              f"({exc.name or exc}); skipped, no timing recorded. "
              "Install it in its own environment to measure it.")
        return None
    p = result["parameters"]
    print(which, "median training time seconds", result["median_seconds"],
          f"(runs: {[round(t, 4) for t in result['times']]}, "
          f"threads={threads}, warm-up excluded)")
    print("Note: 2,410-parameter float64 full-batch eager loop; this time "
          "mostly measures per-operation dispatch overhead, not "
          "framework throughput. Do not quote it as a speed ranking.")
    for name, ids in [("train", tr), ("validation", va), ("test", te)]:
        print(name, evaluate(X[ids], y[ids], p))
    return p

if __name__ == "__main__":
    import argparse
    a = argparse.ArgumentParser()
    a.add_argument("--backend",
                   choices=["numpy", "torch", "tensorflow", "all"],
                   default="numpy")
    a.add_argument("--threads", type=int, default=1,
                   help="thread count requested from every backend")
    a.add_argument("--repeats", type=int, default=3,
                   help="timed runs per backend (median reported)")
    args = a.parse_args()
    dataset = data()  # Loaded once, shared by every backend.
    backends = (["numpy", "torch", "tensorflow"]
                if args.backend == "all" else [args.backend])
    for backend in backends:
        run(backend, threads=args.threads, repeats=args.repeats,
            dataset=dataset)
