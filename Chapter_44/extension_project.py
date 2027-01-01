# SPDX-License-Identifier: MIT
## @file extension_project.py
# @brief AI from the Ground Up - Chapter 44.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Chapter 44 extension: earliest finish and the critical path of a capstone plan (weeks)."""
TASKS = {  # task: (duration_weeks, prerequisites)
    "Proposal": (1, []), "Data": (2, ["Proposal"]), "Baseline": (1, ["Data"]),
    "Model": (3, ["Baseline"]), "Tests": (2, ["Data"]), "Evaluation": (1, ["Model", "Tests"]),
    "Report": (2, ["Evaluation"])}

## @brief Calculate earliest finish times and the critical path.
#  @param tasks  Dict of task to (duration, prerequisites).
#  @return Tuple (finish times, critical path).
def schedule(tasks):
    # Input checks added 1 January 2027: unknown prerequisites, negative durations and cycles.
    for t, (dur, pre) in tasks.items():
        if dur < 0: raise ValueError(f"{t}: duration must be non-negative")
        missing = [p for p in pre if p not in tasks]
        if missing: raise ValueError(f"{t}: unknown prerequisite(s) {missing}")
    state = {}
    def visit(t):
        if state.get(t) == 1: raise ValueError(f"dependency cycle through {t}")
        if state.get(t) != 2:
            state[t] = 1
            for p in tasks[t][1]: visit(p)
            state[t] = 2
    for t in tasks: visit(t)
    finish, via = {}, {}
    ## @brief Calculate a task's earliest finish time, recursively.
    #  @param t  Task name.
    #  @return Earliest finish time.
    def ef(t):
        if t not in finish:
            dur, pre = tasks[t]
            start = max((ef(p) for p in pre), default=0)
            via[t] = max(pre, key=ef) if pre else None
            finish[t] = start + dur
        return finish[t]
    for t in tasks: ef(t)
    end = max(finish, key=finish.get); path = [end]
    while via[path[-1]]: path.append(via[path[-1]])
    return finish, list(reversed(path))

if __name__ == "__main__":
    finish, path = schedule(TASKS)
    for t in TASKS: print(f"{t} finishes_week {finish[t]}")
    print("critical_path", " -> ".join(path), "total_weeks", finish[path[-1]])
