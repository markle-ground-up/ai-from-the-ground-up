# SPDX-License-Identifier: MIT
## @file equipment_agents.py
# @brief AI from the Ground Up - Chapter 34.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Original Chapter 34 teaching example, standard library only.
All records and labels are fictional. No physical equipment, live data or commands.
"""
from collections import Counter
from dataclasses import dataclass
from math import log, isfinite
import re

ACTIONS = ("temperature", "vibration", "assessment", "abstain")
TRAIN = {
    "temperature": [
        "show temperature", "what is the temperature", "read heat value",
        "give temperature degrees", "report thermal reading",
        "how hot is the motor", "display temperature measurement",
    ],
    "vibration": [
        "show vibration", "what is the vibration", "read vibration index",
        "report shaking measurement", "display vibration level",
        "how much vibration", "give vibration reading",
    ],
    "assessment": [
        "assess condition", "review inspection", "classify the motor",
        "give condition category", "predict normal or review",
        "evaluate equipment condition", "is inspection review required",
    ],
    "abstain": [
        "what is the parking fee", "when is lunch", "who owns the building",
        "tell me the address", "what is the weather", "what is the price",
        "give the office phone number",
    ],
}
# Fully separate authored benchmark; no fitting on these strings.
QUESTIONS = [
    ("temperature in degrees please", "temperature"),
    ("how hot is this equipment", "temperature"),
    ("thermal reading please", "temperature"),
    ("give me the vibration measurement", "vibration"),
    ("how much shaking", "vibration"),
    ("vibration level please", "vibration"),
    ("predict the condition category", "assessment"),
    ("does the motor need inspection", "assessment"),
    ("evaluate whether review is needed", "assessment"),
    ("where is the parking lot", "abstain"),
    ("what is the lunch price", "abstain"),
    ("describe the paint color", "abstain"),
]
# Training examples: (temperature °C, fictional vibration index, category).
TRAIN_READINGS = [
    (32, 2, "normal"), (36, 1, "normal"), (42, 3, "normal"),
    (70, 7, "review"), (66, 8, "review"), (73, 6, "review"),
]
RECORDS = {
    "M1": {"temperature_c": 38, "vibration_index": 2},
    "M2": {"temperature_c": 69, "vibration_index": 7},
    "M3": {"temperature_c": 51, "vibration_index": 5},
}
# These ranges are teaching constraints, not physical safety limits.
## @brief Split text into lowercase words.
#  @param text  Input text.
#  @return List of words.
def tokens(text):
    return re.findall(r"[a-z]+", text.lower())

## @brief Question router using multinomial naive Bayes with add-one smoothing (Chapter 16).
class LearnedRouter:
    """Multinomial Naive Bayes with add-one smoothing (Chapter 16)."""
    ## @brief Learn word counts and class priors from the training questions.
    #  @param train  Dict of label to example questions.
    def __init__(self, train=TRAIN):
        self.counts = {label: Counter(w for x in docs for w in tokens(x))
                       for label, docs in train.items()}
        self.vocab = set().union(*(set(c) for c in self.counts.values()))
        self.priors = {label: len(docs) / sum(map(len, train.values()))
                       for label, docs in train.items()}
    ## @brief Calculate the log-probability of each label.
    #  @param question  Question.
    #  @return Dict of label to score.
    def scores(self, question):
        words = [w for w in tokens(question) if w in self.vocab]
        return {label: log(self.priors[label]) + sum(
            log((counts[w] + 1) / (sum(counts.values()) + len(self.vocab)))
            for w in words) for label, counts in self.counts.items()}
    ## @brief Route a question to the most probable label, or abstain if no known word is present.
    #  @param question  Question.
    #  @return Label or "abstain".
    def __call__(self, question):
        # No recognized task-indicative vocabulary: abstain, not a random guess.
        common = {"what", "is", "the", "give", "me", "tell", "how", "much"}
        if not (set(tokens(question)) & (self.vocab-common)):
            return "abstain"
        values = self.scores(question)
        ranked = sorted(values, key=values.get, reverse=True)
        if values[ranked[0]] - values[ranked[1]] < 0.15:
            return "abstain"
        return ranked[0]

## @brief Route a question by keyword (the baseline).
#  @param question  Question.
#  @return "temperature", "vibration" or "abstain".
def keyword_router(question):
    words = set(tokens(question))
    if "temperature" in words: return "temperature"
    if "vibration" in words: return "vibration"
    if "condition" in words: return "assessment"
    return "abstain"

## @brief Reading classifier using one nearest neighbor (Chapter 14).
class MonitoringAgent:
    """1-nearest neighbour learned from labeled examples (Chapter 14)."""
    ## @brief Store the labeled example readings.
    #  @param train  Sequence of (temperature, vibration, label).
    def __init__(self, train=TRAIN_READINGS):
        self.examples = tuple(train)
    ## @brief Calculate scaled distances to the stored examples.
    #  @param reading  Reading dict.
    #  @return List of (squared distance, label).
    def distances(self, reading):
        t, v = reading["temperature_c"], reading["vibration_index"]
        # Scale the two coordinates using fixed teaching scales.
        return [(((t-a)/10)**2 + ((v-b)/2)**2, label)
                for a,b,label in self.examples]
    ## @brief Classify a reading by its nearest example.
    #  @param reading  Reading dict.
    #  @return "normal" or "review".
    def __call__(self, reading):
        # Conservative, deterministic tie rule: review on ties across classes.
        distances = self.distances(reading)
        best = min(d for d,_ in distances)
        labels = {label for d,label in distances if abs(d-best) < 1e-12}
        return "normal" if labels == {"normal"} else "review"

## @brief Check that a reading has exactly the expected fields within range.
#  @param record  Reading to check.
#  @return True if valid.
def valid_reading(record):
    if not isinstance(record, dict) or set(record) != {"temperature_c","vibration_index"}:
        return False
    for key, low, high in [("temperature_c", -20, 100), ("vibration_index", 0, 10)]:
        v=record[key]
        if type(v) not in (int,float) or not isfinite(v) or not low<=v<=high:
            return False
    return True

## @brief Coordinate the agents: route, check the reading, require approval and stay within the budget.
#  @param question   Question.
#  @param equipment  Equipment ID.
#  @param router     Router (default LearnedRouter).
#  @param monitor    Monitor (default MonitoringAgent).
#  @param approved   Simulated trusted approval from the caller, never from a model.
#  @param budget     Maximum steps.
#  @param records    Readings by equipment ID.
#  @return Dict of status, steps, trace and report.
def run(question, equipment="M1", *, router=None, monitor=None, approved=False,
        budget=4, records=None):
    """Coordinator: chooses actions via model proposals; enforces fixed state transitions.
    Approval is a simulated trusted Boolean supplied by the caller, never by a model.
    """
    if type(budget) is not int or not 0 <= budget <= 12:
        raise ValueError("budget must be an integer from 0 through 12")
    if not isinstance(question,str) or len(question)>300 or type(approved) is not bool:
        raise ValueError("invalid teaching request")
    router = LearnedRouter() if router is None else router
    monitor = MonitoringAgent() if monitor is None else monitor
    records = RECORDS if records is None else records
    trace = []
    ## @brief Add a step to the trace if the budget allows.
    #  @param role   Agent role.
    #  @param event  Event description.
    #  @return True if recorded.
    def step(role,event):
        if len(trace)>=budget: return False
        trace.append({"role":role, "event":event}); return True
    ## @brief Build the final result.
    #  @param status  Final status.
    #  @param result  Report, if any.
    #  @return Dict of status, steps, trace and report.
    def finish(status,result=None):
        return {"status":status,"steps":len(trace),"trace":trace,"report":result}
    if not step("planning agent","select permitted operation"):
        return finish("budget_exhausted")
    try:
        action=router(question)
    except Exception:
        return finish("model_unavailable")
    if not isinstance(action,str) or action not in ACTIONS:
        return finish("invalid_proposal")
    trace[-1]["proposal"]=action
    if action=="abstain": return finish("insufficient_evidence")
    if not step("collection tool","read one synthetic equipment record"):
        return finish("budget_exhausted")
    record=records.get(equipment)
    if not valid_reading(record): return finish("invalid_record")
    record=dict(record)
    if action=="assessment":
        if not step("monitoring agent","select inspection category using fitted examples"):
            return finish("budget_exhausted")
        try:
            category=monitor(dict(record))
        except Exception:
            return finish("model_unavailable")
        if not isinstance(category,str) or category not in ("normal","review"):
            return finish("invalid_proposal")
        candidate={"source":equipment,"category":category,"reading":record}
    else:
        field={"temperature":"temperature_c","vibration":"vibration_index"}[action]
        candidate={"source":equipment,field:record[field]}
    if not step("verification function","check source, fields and values"):
        return finish("budget_exhausted")
    # Exact, independent evidence check; verifies representation, not model correctness.
    source=records.get(equipment)
    if not valid_reading(source): return finish("verification_failed")
    if action=="assessment":
        verified=(set(candidate)=={"source","category","reading"}
                  and candidate["source"]==equipment and candidate["reading"]==source
                  and candidate["category"] in ("normal","review"))
    else:
        verified=(set(candidate)=={"source",field} and candidate["source"]==equipment
                  and candidate[field]==source[field])
    if not verified: return finish("verification_failed")
    if not approved: return finish("awaiting_approval")
    return finish("released",candidate)

## @brief Compare the keyword and learned routers, then print worked coordinator runs.
def evaluate():
    for name, router in [("keyword baseline", keyword_router),("learned router", LearnedRouter())]:
        predictions=[router(q) for q,_ in QUESTIONS]
        correct=sum(p==y for p,(_,y) in zip(predictions, QUESTIONS))
        print(f"{name}: {correct}/{len(QUESTIONS)} correct")
        for (q,y),p in zip(QUESTIONS,predictions):
            print(f"  {y:12s} {p:12s} {q}")
    print("\nWorked runs (no real equipment):")
    for q,m,a,b in [("thermal reading please","M1",True,4),
                     ("predict the condition category","M2",True,4),
                     ("predict the condition category","M2",False,4),
                     ("predict the condition category","M2",True,3),
                     ("where is the parking lot","M1",True,4)]:
        outcome=run(q,m,approved=a,budget=b)
        print(q, m, "→", outcome["status"], outcome["steps"], outcome["report"])
    print("monitor distances M2", MonitoringAgent().distances(RECORDS["M2"]))
if __name__=="__main__": evaluate()
