# SPDX-License-Identifier: MIT
## @file check_platform.py
# @brief AI from the Ground Up - Shared project resource.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Run every companion chapter on this computer and write platform_check_report.csv.

Usage (from the extracted companion folder, inside an environment created from requirements-all.txt):
    python check_platform.py              # all chapters
    python check_platform.py 02 13 45     # selected chapters

The chapter folders are copied to a temporary work folder first, so nothing here is modified.
The Chapter 25 framework validation script, the optional local-LLM router and the Chapter 2
environment probe are skipped: they need separate environments or services (see their READMEs).
Chapter 25's unit tests still run, but no Chapter 25 program is run: its README lists only the
framework validation script, which is skipped.
Exit status 0 means: no program failed, no test failed, and no output differed unexpectedly.
"""
import csv, math, os, platform, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKIP = {"local_llm_router.py", "AI_Chapter_25_Validation.py", "env_probe.py"}
REF = {("Chapter_34", "agent_project.py"): "baseline_run.txt", ("Chapter_34", "equipment_agents.py"): "reference_run.txt",
       ("Chapter_34", "parallel_agents.py"): "parallel_reference_run.txt", ("Chapter_02", "regression.py"): "expected_results.txt",
       ("Chapter_03", "benchmark_interleaved.py"): "interleaved_reference_run.txt",
       ("Chapter_40", "authorization_project.py"): "reference_authorization_run.txt",
       ("Chapter_40", "extension_further.py"): "reference_extension_further_run.txt",
       ("Chapter_42", "adversarial_project.py"): "reference_adversarial_run.txt",
       ("Chapter_43", "guard_hardened.py"): "reference_hardened_run.txt",
       ("Chapter_43", "extension_hardened.py"): "reference_extension_hardened_run.txt"}
BENCHMARKS = {("Chapter_03", "benchmark.py"), ("Chapter_03", "benchmark_interleaved.py")}
# Ignore only complete, recognized environment-report lines, never arbitrary text.
VERSION = r"[0-9]+(?:\.[0-9]+){1,3}(?:[A-Za-z0-9.+-]+)?"
ENV_LINES = [
    re.compile(rf"(?:Python|NumPy|pandas|scikit-learn|matplotlib|seaborn|threadpoolctl): {VERSION}",re.I),
    re.compile(rf"Packages: {VERSION}(?: {VERSION})+"),
    re.compile(rf"NumPy: {VERSION} pandas: {VERSION}"),
    re.compile(r"Interpreter: .+"),
]
NUM = re.compile(r"[-+]?(?:\d+\.\d*|\.\d+|\d+)(?:[eE][-+]?\d+)?")
TIMING_ROW = re.compile(r"\s*(\d+)\s+(\d+)\s+(\[[^]]*\])\s+([0-9]+\.[0-9]+) ms\s+([0-9]+\.[0-9]+)x(?:\s+WARNING:.*)?")
MLP_ROW = re.compile(r"(MLPClassifier \{'model__alpha': [0-9.]+\}) ([0-9]+(?:\.[0-9]+)?)")
MLP_FOLD_ROW = re.compile(r"(  MLPClassifier \{'model__alpha': [0-9.]+\}) ([0-9]+\.[0-9]+) \+/- ([0-9]+\.[0-9]+)")
PARALLEL_ROW = re.compile(r"(Median sequential seconds:|Median parallel seconds:|Observed speedup:) ([0-9]+(?:\.[0-9]+)?)")

## @brief Remove only explicitly identified environment lines from generic output.
# @param output  Output text.
# @return List of remaining lines.
def substantive_lines(output):
    return [line.rstrip() for line in output.strip().splitlines()
            if not any(pattern.fullmatch(line.strip()) for pattern in ENV_LINES)]

## @brief Compare text and finite numeric tokens; integer changes are never rounded away.
# @param expected  Reference text.
# @param actual    Actual text.
# @return Match description, or None for a real difference.
def compare(expected,actual):
    a,b=substantive_lines(expected),substantive_lines(actual)
    if a==b:
        return "same" if expected.strip()==actual.strip() else "same (environment lines ignored)"
    if len(a)!=len(b):return None
    for x,y in zip(a,b):
        if NUM.sub("#",x)!=NUM.sub("#",y):return None
        for u,v in zip(NUM.findall(x),NUM.findall(y)):
            if u==v:continue
            if re.fullmatch(r"[-+]?\d+",u) and re.fullmatch(r"[-+]?\d+",v):
                if int(u)!=int(v):return None
            else:
                fu,fv=float(u),float(v)
                if not (math.isfinite(fu) and math.isfinite(fv) and math.isclose(fu,fv,rel_tol=1e-9,abs_tol=1e-12)):
                    return None
    return "same within floating-point tolerance"

## @brief Replace only permitted variable fields in explicitly identified outputs; drop machine-specific optional lines.
# @param output   Program output.
# @param chapter  Chapter folder name.
# @param script   Exact program filename.
# @return Normalized lines, with all other content unchanged.
def variable_fields(output,chapter,script):
    lines=[]
    for line in substantive_lines(output):
        m=None
        if (chapter,script) in BENCHMARKS:
            # Printed only on some systems (Linux affinity) or when a BLAS library caps the thread count.
            if re.fullmatch(r"Logical CPUs allowed: \d+",line) or re.fullmatch(r"Requested limit not confirmed: .+",line) or re.fullmatch(r"CPU quota \(cgroup\): .+",line):
                continue
            if re.fullmatch(r"Warning: requested limit \d+ exceeds the \d+ logical CPUs allowed;.*",line):
                continue
            elif re.fullmatch(r"(?:System|Processor): .+",line) or re.fullmatch(r"Physical cores: \d+",line) or re.fullmatch(r"Logical CPUs (?:allowed|reported): \d+",line) or re.fullmatch(r"Backend: \[.*\]",line):
                line=line.split(":",1)[0]+": <environment>"
            else:
                m=TIMING_ROW.fullmatch(line)
                if m and float(m[4])>=0 and float(m[5])>=0 and all(math.isfinite(float(m[k])) for k in (4,5)):
                    # Matrix size and requested thread count must match; the limit the BLAS library
                    # reports depends on the machine's cores, so it may differ.
                    line=f"{m[1]} {m[2]} <reported limits> <elapsed> <speedup>"
        elif (chapter,script)==("Chapter_34","parallel_agents.py"):
            m=PARALLEL_ROW.fullmatch(line)
            if m and math.isfinite(float(m[2])) and float(m[2])>0:
                line=m[1]+" <measurement>"
        elif (chapter,script)==("Chapter_45","ml_project.py"):
            m=MLP_ROW.fullmatch(line)
            if m and 0<=float(m[2])<=1:
                line=m[1]+" <MLP validation score>"
            m=MLP_FOLD_ROW.fullmatch(line)
            if m and 0<=float(m[2])<=1 and 0<=float(m[3])<=1:
                line=m[1]+" <MLP validation score and SD>"
        lines.append(line)
    return lines

## @brief Classify an output difference using narrow, script-specific allowances.
# @param reference  Reference output.
# @param actual     Actual output.
# @param chapter    Chapter folder name.
# @param script     Exact program filename.
# @return Match description or explicit unexpected difference.
def compare_program(reference,actual,chapter,script):
    normal=compare(reference,actual)
    if normal is not None:return normal
    allowed={("Chapter_03","benchmark.py"):"timing fields and machine metadata",
             ("Chapter_03","benchmark_interleaved.py"):"timing fields and machine metadata",
             ("Chapter_34","parallel_agents.py"):"timing fields only",
             ("Chapter_45","ml_project.py"):"MLP validation score fields only"}
    why=allowed.get((chapter,script))
    if why and compare("\n".join(variable_fields(reference,chapter,script)),
                       "\n".join(variable_fields(actual,chapter,script))) is not None:
        return f"differs (expected: {why})"
    return "UNEXPECTED DIFFERENCE - see platform_check_outputs"


## @brief Find the programs a chapter README says to run.
#  @param folder  Chapter folder.
#  @return List of script names.
def readme_scripts(folder):
    readme = folder / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.exists() else ""
    found = []
    for name in re.findall(r"python(?:\.exe)?\s+([A-Za-z0-9_]+\.py)", text):
        if name not in found and name not in SKIP and (folder / name).exists():
            found.append(name)
    return found


## @brief Run a command with a fixed environment and time it.
#  @param cmd  Command list.
#  @param cwd  Working directory.
#  @return Tuple (completed process, seconds).
def run(cmd, cwd):
    start = time.perf_counter()
    env = {**os.environ, "MPLBACKEND": "Agg", "PYTHONHASHSEED": "0", "PYTHONIOENCODING": "utf-8"}
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=1200)
    return p, time.perf_counter() - start


OUT = ROOT / "platform_check_outputs"   # actual output of every program that differed


## @brief Run every chapter's programs and tests and write the report.
#  @param selected  Chapter numbers to run, or empty for all.
#  @return Exit status: 0 if everything passed, 1 otherwise.
def main(selected):
    chapters = sorted(d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("Chapter_"))
    if selected:
        chapters = [d for d in chapters if d.name[-2:] in selected]
    rows = []
    with tempfile.TemporaryDirectory() as tmp:
        for src in chapters:
            work = Path(tmp) / src.name
            shutil.copytree(src, work)
            for script in readme_scripts(src):
                p, secs = run([sys.executable, script], work)
                if script == "extension_project.py": refname = "reference_extension_run.txt"
                elif (src.name, script) in REF: refname = REF[(src.name, script)]
                elif script == readme_scripts(src)[0]: refname = "reference_run.txt"
                else: refname = None
                ref = work / refname if refname else None
                same = ""
                if p.returncode == 0:
                    if ref is None or not ref.exists():
                        same = "UNEXPECTED DIFFERENCE - missing reference file"
                    else:
                        same = compare_program(ref.read_text(encoding="utf-8"),p.stdout,src.name,script)
                    if same != "same":
                        OUT.mkdir(exist_ok=True)
                        (OUT / f"{src.name}_{script}.txt").write_text(p.stdout,encoding="utf-8")
                rows.append([src.name, script, "ok" if p.returncode == 0 else f"exit {p.returncode}", f"{secs:.1f}", same,
                             p.stderr.strip().splitlines()[-1][:160] if p.returncode and p.stderr.strip() else ""])
            if any(f.name.startswith("test_") for f in src.glob("test_*.py")):
                p, secs = run([sys.executable, "-m", "unittest", "discover"], work)
                summary = [l for l in p.stderr.splitlines() if l.startswith("Ran ")]
                rows.append([src.name, "unittest", "ok" if p.returncode == 0 else "FAILED", f"{secs:.1f}", "",
                             (summary[0] if summary else "") + ("" if p.returncode == 0 else " | " + p.stderr.strip().splitlines()[-1][:120])])
            print(src.name, *[r[2] for r in rows if r[0] == src.name], flush=True)
        if not selected:
            p, secs=run([sys.executable,"-m","unittest","test_platform_checker"],ROOT)
            summary=[line for line in p.stderr.splitlines() if line.startswith("Ran ")]
            rows.append(["Platform_Checker","unittest","ok" if p.returncode==0 else "FAILED",f"{secs:.1f}","",
                         (summary[0] if summary else "")+("" if p.returncode==0 else " | "+p.stderr.strip().splitlines()[-1][:120])])
        cum = ROOT / "Cumulative_Project"
        if cum.exists() and not selected:
            work = Path(tmp) / cum.name
            shutil.copytree(cum, work)
            p, secs = run([sys.executable, "test_checkpoints.py"], work)
            summary = [l for l in p.stderr.splitlines() if l.startswith("Ran ")]
            rows.append([cum.name, "unittest", "ok" if p.returncode == 0 else "FAILED", f"{secs:.1f}", "",
                         (summary[0] if summary else "") + ("" if p.returncode == 0 else " | " + p.stderr.strip().splitlines()[-1][:120])])
            print(cum.name, rows[-1][2], flush=True)
    out = ROOT / "platform_check_report.csv"
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["# python", platform.python_version(), platform.platform(), platform.machine()])
        w.writerow(["chapter", "program", "result", "seconds", "reference_output", "note"])
        w.writerows(rows)
    failed = [r for r in rows if r[2] not in ("ok", "skipped")]
    skipped = [r for r in rows if r[2] == "skipped"]
    programs = [r for r in rows if r[1] not in ("unittest", "-") and r[2] == "ok"]
    suites = [r for r in rows if r[1] == "unittest"]
    tests = sum(int(m.group(1)) for r in suites for m in [re.search(r"Ran (\d+) test", r[5])] if m)
    count = lambda pred: sum(1 for r in programs if pred(r[4]))
    unexpected = [r for r in programs if r[4].startswith("UNEXPECTED")]
    print(f"\nPrograms run: {len(programs)} | exact: {count(lambda x: x == 'same')} | "
          f"same apart from environment lines or rounding: {count(lambda x: x.startswith('same ') )} | "
          f"expected differences: {count(lambda x: x.startswith('differs'))} | "
          f"UNEXPECTED differences: {len(unexpected)} | no reference: {count(lambda x: x == 'no reference file')}")
    print(f"Unit-test suites: {len(suites)} ({tests} tests) | failed runs: {len(failed)} | skipped: {len(skipped)}")
    print(f"Report: {out.name}" + (f"; differing outputs saved in {OUT.name}/" if OUT.exists() else ""))
    return 1 if failed or unexpected else 0


if __name__ == "__main__":
    sys.exit(main(set(a.zfill(2) for a in sys.argv[1:])))
