# SPDX-License-Identifier: MIT
## @file test_platform_checker.py
# @brief Acceptance tests for the platform comparison policy.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted code developed with AI assistance.
# @note Preserve third-party notices; see AUTHORS.md and THIRD_PARTY_NOTICES.md.
import unittest
from pathlib import Path
from check_platform import compare,compare_program,REF,ROOT,readme_scripts
ROOT=Path(__file__).resolve().parent

## @brief Read an existing reference fixture.
# @param path Relative fixture path.
# @return Reference text.
def fixture(path):
    return (ROOT/path).read_text(encoding="utf-8")

## @brief Tests distinguish narrow allowed changes from incorrect output.
class TestComparison(unittest.TestCase):
    ## @brief Environment fields do not hide a model metric.
    def test_environment(self):
        self.assertTrue(compare("Python: 3.12.16\nscore 0.9","Python: 3.14.11\nscore 0.9").startswith("same"))
        self.assertIsNone(compare("Python model 0.95","Python model 0.01"))
    ## @brief Numeric tolerance cannot conceal integer, nonfinite, or substantive changes.
    def test_numbers(self):
        self.assertIsNotNone(compare("RMSE 20.747616868048105","RMSE 20.747616868048098"))
        self.assertIsNone(compare("count 1000000000000","count 1000000000001"))
        self.assertIsNone(compare("score 1e999","score 1e998"))
        self.assertIsNone(compare("score 0.9","score 0.1"))
    ## @brief Changing table shape or wording must fail.
    def test_structure(self):
        self.assertIsNone(compare("A 2\nB 3","A 2"))
        self.assertIsNone(compare("correct 2","incorrect 2"))
    ## @brief Benchmark timing can vary; matrix size and requested thread count cannot.
    def test_matrix(self):
        a=fixture("Chapter_03/reference_run.txt")
        b=a.replace("0.084 ms","0.112 ms")
        self.assertTrue(compare_program(a,b,"Chapter_03","benchmark.py").startswith("differs"))
        self.assertTrue(compare_program(a,b.replace("128  1  [1]","128  2  [1]"),"Chapter_03","benchmark.py").startswith("UNEXPECTED"))
        self.assertTrue(compare_program(a,b.replace("128  1  [1]","129  1  [1]"),"Chapter_03","benchmark.py").startswith("UNEXPECTED"))
        self.assertTrue(compare_program(a,b.replace("2048  8  [8]","2048  8  [8]\nextra line"),"Chapter_03","benchmark.py").startswith("UNEXPECTED"))
    ## @brief Windows and macOS do not print the Linux-only "Logical CPUs allowed" line.
    def test_matrix_without_affinity_line(self):
        a=fixture("Chapter_03/reference_run.txt")
        b="\n".join(l for l in a.splitlines() if not l.startswith("Logical CPUs allowed"))
        self.assertTrue(compare_program(a,b,"Chapter_03","benchmark.py").startswith("differs"))
    ## @brief On a computer with fewer cores the BLAS library may cap the reported thread limit.
    def test_matrix_fewer_cores(self):
        a=fixture("Chapter_03/reference_run.txt")
        lines=[]
        for l in a.splitlines():
            if "  8  [8]" in l:
                lines.append("Requested limit not confirmed: 8 [4]"); l=l.replace("  8  [8]","  8  [4]")
            lines.append(l)
        self.assertTrue(compare_program(a,"\n".join(lines),"Chapter_03","benchmark.py").startswith("differs"))
    ## @brief Parallel timing can vary but outcome agreement cannot.
    def test_parallel(self):
        a=fixture("Chapter_34/parallel_reference_run.txt")
        b=a.replace("0.2008","0.2015")
        self.assertTrue(compare_program(a,b,"Chapter_34","parallel_agents.py").startswith("differs"))
        self.assertTrue(compare_program(a,b.replace("Outputs and traces match","Outputs and traces differ"),"Chapter_34","parallel_agents.py").startswith("UNEXPECTED"))
    ## @brief MLP candidate scores may vary without hiding chosen models or test results.
    def test_mlp(self):
        a=fixture("Chapter_45/reference_run.txt")
        b=a.replace("0.7797","0.7796")
        self.assertTrue(compare_program(a,b,"Chapter_45","ml_project.py").startswith("differs"))
        self.assertTrue(compare_program(a,b.replace("selected LogisticRegression","selected MLPClassifier"),"Chapter_45","ml_project.py").startswith("UNEXPECTED"))
        self.assertTrue(compare_program(a,b.replace("0.8249","0.8000"),"Chapter_45","ml_project.py").startswith("UNEXPECTED"))
    ## @brief A chapter-specific exception must not apply to another script.
    def test_scope(self):
        self.assertTrue(compare_program("data 1","data 2","Chapter_03","extension_project.py").startswith("UNEXPECTED"))

    ## @brief Every program a README lists has a reference file (added 1 January 2027).
    def test_every_listed_program_has_reference(self):
        for folder in sorted(d for d in ROOT.iterdir() if d.is_dir() and d.name.startswith("Chapter_")):
            scripts=readme_scripts(folder)
            for script in scripts:
                if script=="extension_project.py": name="reference_extension_run.txt"
                elif (folder.name,script) in REF: name=REF[(folder.name,script)]
                elif script==scripts[0]: name="reference_run.txt"
                else: self.fail(f"{folder.name}/{script} has no reference mapping")
                self.assertTrue((folder/name).exists(),f"{folder.name}/{name} missing")
    ## @brief The interleaved benchmark's artefact warnings are timing fields, not differences.
    def test_interleaved_matrix(self):
        a=fixture("Chapter_03/interleaved_reference_run.txt")
        b=fixture("Chapter_03/interleaved_repeat_run.txt")
        self.assertTrue(compare_program(a,b,"Chapter_03","benchmark_interleaved.py").startswith("differs"))
        self.assertTrue(compare_program(a,b.replace("2048  8  [8]","2048  4  [8]"),"Chapter_03","benchmark_interleaved.py").startswith("UNEXPECTED"))
    ## @brief Chapter 45's MLP fold lines may vary; the logistic-regression lines may not (added 1 January 2027).
    def test_mlp_fold_rows(self):
        a=fixture("Chapter_45/reference_run.txt")
        b=a.replace("  MLPClassifier {'model__alpha': 0.1} 0.7718 +/- 0.0230","  MLPClassifier {'model__alpha': 0.1} 0.7797 +/- 0.0241")
        self.assertNotEqual(a,b)
        self.assertTrue(compare_program(a,b,"Chapter_45","ml_project.py").startswith("differs"))
        c=a.replace("  LogisticRegression {'model__C': 0.1} 0.8416 +/- 0.0341","  LogisticRegression {'model__C': 0.1} 0.9416 +/- 0.0341")
        self.assertTrue(compare_program(a,c,"Chapter_45","ml_project.py").startswith("UNEXPECTED"))
if __name__=="__main__":unittest.main(verbosity=2)
