# Chapter 34 — AI Agents, Tools and Multi-Agent Workflows
## Required route — ordinary computer, no packages or accounts
Use book target Python 3.14.11 in a local project folder. The reference output was produced with Python 3.12.16; the folder has since been validated on Python 3.14.11 (see below).

From the extracted directory (Windows PowerShell or a terminal):
    python agent_project.py
    python equipment_agents.py
    python -m unittest discover -v

The first is the original deterministic workflow; the second is a bounded, learned-model workflow. It fits a small multinomial Naive Bayes classifier on 28 authored training phrases and uses 1-nearest neighbor on six fictional sensor examples. There are 12 separate authored questions, not a population sample; do not tune settings on these questions and then report them as independent. The router selects an allowed operation, the monitoring model selects an inspection category from synthetic readings, and independent deterministic code enforces input validity, a budget and simulated approval. The code never connects to or controls real equipment. It is neither a general-purpose assistant nor an operational inspection system. The monitoring label is not a verified fault diagnosis.

The companion includes a notebook, tests and reference output. All 17 tests passed, including two baseline tests and two mock-LLM adapter tests. The latter validate parsing and integration, not a real LLM.

## Optional local LLM extension
If a suitable instructor-approved local Ollama model and loopback-only server are already available:
    python local_llm_router.py --model NAME_OF_INSTALLED_LOCAL_MODEL

Replace the placeholder with the exact locally installed non-cloud model name. Confirm local execution and model suitability; no confidential data, accounts or network tools are required. The optional script only sends the 12 invented benchmark questions to the local HTTP endpoint at 127.0.0.1:11434. It does not download a model, run shell commands, invoke arbitrary tools, or change permissions. The model's JSON proposal is checked and processed by the same limited coordinator. The script reports model errors; no LLM runtime was available for live validation here. A local server alone does not establish that a model is local: select a verified installed non-cloud model. No claim that model configuration, hardware or package support has been validated for your machine.

Official documentation: https://docs.ollama.com/capabilities/structured-outputs
Framework comparison references (not required dependencies):
- https://openai.github.io/openai-agents-python/
- https://docs.langchain.com/oss/python/langgraph/overview
- https://learn.microsoft.com/en-us/agent-framework/user-guide/overview

## Extension exercise
Add independently authored questions and record known intended operations before evaluating. Compare the keyword baseline, learned router and optional local LLM on identical questions. Include unsupported and ambiguous requests. Report task correctness, abstention, errors, policy compliance and event counts separately. Compare one model with the monitor as an ordinary classifier tool against a multi-role decomposition; justify any added complexity. A higher benchmark accuracy does not establish safe deployment.

## Parallel-work extension
    python parallel_agents.py

Two independent monitoring jobs each include an artificial 0.10 s wait to represent a task waiting for data. Compare five sequential and concurrent runs, check identical outputs and calculate speedup from median elapsed times. This illustrates overlapping waits, not throughput of a real model, sensor or service; actual CPU-bound workloads, contention and coordination overhead can change results. No threads are created beyond a two-worker pool.

## Validation status (revalidated 1 January 2027)

On 1 January 2027 this folder was rerun on the book target, CPython 3.14.11 on Linux. Programs: agent_project.py matched its reference output exactly; equipment_agents.py matched its reference output exactly; parallel_agents.py differed only in timing fields only, as expected. Unit-test discovery ran 17 tests, all passed (see test_results.txt). The notebook Chapter_34_Experiment.ipynb ran top to bottom without errors. The code uses only the Python standard library. See validation_python_3.14.11.txt for the dated history.

## Reading the results (added 1 January 2027)

- In agent_project.py the approval check accepts any truthy value, so approved="yes" releases the action; it shows the baseline pattern, not a safe one. equipment_agents.py accepts only a real boolean, but the approval is still a caller-supplied value, not bound to a person, a report or a time (Chapter 43's hardened guard shows a bound approval).
- The routing benchmark (learned 12/12 vs keyword 7/12) uses 12 requests written by the same author as the training phrases, with high word overlap; it is a demonstration, not a measure of routing accuracy.
- A request that mixes two intents, negates one, or is ambiguous is routed to a single action without asking for clarification, and the equipment ID is whatever the caller passes in.
