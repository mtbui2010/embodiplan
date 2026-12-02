---
sources: [embodiplan/__init__.py, embodiplan/base.py, embodiplan/action_model.py, embodiplan/sage.py, embodiplan/memory_retriever.py, embodiplan/robot_prompt.py, CLAUDE.md, README.md, robot_agent:robot_agent/core/planning/backends/pyplanner_sage.py, robot_agent:robot_agent/core/planning/action_model.py]
verified_at: d06ef8a
---

# Where embodiplan fits

!!! abstract "In this page"
    - **The block:** embodiplan is part of CORE, next to `robot_agent`.
    - **One picture inside the repo**, and who calls it.
    - **What is special about the design**, each point with a file and line you can open.
    - **A reading order** for the rest of this site.

## The block it belongs to

The whole system has four blocks: PEOPLE, CORE, ROBOTS and AI SERVERS. embodiplan is in **CORE**, with `robot_agent`. The [map of all ten repos](https://mtbui2010.github.io/robot_agent/start/map/) is on the `robot_agent` site.

**What it does.** It is a Python library. You give it a task in words, a short scene text and the names of the visible objects. It asks an LLM for a plan and returns steps such as `Find Mug`, `Pick Mug`, plus metrics. Some planners also check the plan with a symbolic rule set before they return it.

**What it does not do.** It does not move a robot, run a server, or hold a web page. It has no connection to ROS and no list of robots. The caller runs the steps; the LLM server (Ollama by default) is a separate program.

!!! note "The SAGE planner and its old name"
    SAGE was called GRACE in earlier versions. The old registry key `GRACE` and the class name `GRACEPlanner` still work as deprecated aliases ([`__init__.py:78-80`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/__init__.py#L78-L80)).

## Inside the repo (level 2)

```mermaid
flowchart TB
    CALL["caller<br/>robot_agent or your script"]
    REG["registry<br/>get('SAGE', ...)"]
    PL["planner<br/>one of 11, BasePlanner"]
    LLM["LLMBackend<br/>ollama / openai / gemini"]
    SRV["LLM server<br/>Ollama on localhost:11434"]
    AM["action_model<br/>check / apply / simulate"]
    MEM["MemoryRetriever<br/>seed plans + live episodes"]
    CALL -- "Python call" --> REG
    REG --> PL
    PL -- "_chat(messages)" --> LLM
    LLM -- "HTTP POST /api/chat" --> SRV
    PL -- "simulate(plan)" --> AM
    PL -- "retrieve(task)" --> MEM
```

The last two arrows are used by SAGE only. The other planners use the registry, the planner and the LLM backend.

**Who calls it, and whom it calls.**

- **Called by:** `robot_agent`, in [`pyplanner_sage.py:223`](https://github.com/mtbui2010/robot_agent/blob/main/robot_agent/core/planning/backends/pyplanner_sage.py#L223) (`embodiplan.get("SAGE", **selected)`) and in [`core/planning/action_model.py:27`](https://github.com/mtbui2010/robot_agent/blob/main/robot_agent/core/planning/action_model.py#L27) (`from embodiplan import action_model`). Any Python script can call it too. Line numbers are from the `robot_agent` checkout read on the day of writing.
- **Calls:** the LLM server over HTTP, in [`base.py:331`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/base.py#L331) (`/api/chat` for Ollama), or the OpenAI or Gemini API ([`base.py:423-437`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/base.py#L423-L437)). The default host is `http://localhost:11434` ([`base.py:22`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/base.py#L22)).

### A real output from this page's repo

This runs no LLM and needs no server. It asks the action model whether `Pick Mug` is allowed before any `Find`.

```python
import embodiplan
from embodiplan import action_model as am
print(sorted(embodiplan.REGISTRY))
print(embodiplan.ACTION_MODEL_VERSION, embodiplan.DEFAULT_HOST)
print(am.simulate([{"action": "Pick", "object": "Mug"}], visible_objects=["Mug"]).violations)
```

Output, run on 2026-12-02 at commit `d06ef8a` (version 0.2.8) with `PYTHONPATH=$PWD python3 -c ...` from the repo root:

```text
['CoT', 'Direct', 'Few-Shot CoT', 'Hierarchical', 'Hierarchical Few-Shot', 'LLM Router', 'LLM+P', 'ReAct', 'SAGE', 'SayCan', 'Self-Refine']
1.0 http://localhost:11434
[StepViolation(index=0, step={'action': 'Pick', 'object': 'Mug'}, code='no_find_before_pick', reason='Pick requires a preceding Find of the target object', severity='error')]
```

Not run for this page: a plan from a real LLM (it needs a model server), and a screenshot of any web page (the library has none).

## What is special about the design

1. **One interface for 11 algorithms.** Every planner is a `BasePlanner` with `generate_plan` and `replan`, and the registry maps a key to a class. A caller changes the algorithm by changing one string. Evidence: [`base.py:526`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/base.py#L526) (the base class), [`__init__.py:98-110`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/__init__.py#L98-L110) (the registry).
2. **The action rules live in one file, with a version.** `action_model.py` is the one public source of preconditions and effects. It exposes `check`, `apply` and `simulate`, and a rule change must bump `ACTION_MODEL_VERSION` and `CHANGELOG.md`. Evidence: [`action_model.py:1-17`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/action_model.py#L1-L17), [`action_model.py:29`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/action_model.py#L29), rule 2 in `CLAUDE.md`. `robot_agent` reads these rules instead of keeping a copy (`core/planning/action_model.py:1-6` in that repo).
3. **The robot is passed in, not built in.** SAGE plans for a generic household robot by default. A caller gives it the robot's actions, a short description and its body limits (`capabilities`), and the prompts and the checks change to match. With none given, the default prompts are returned byte for byte. Evidence: [`robot_prompt.py:1-15`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/robot_prompt.py#L1-L15), [`sage.py:380-407`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/sage.py#L380-L407).
4. **The LLM sits behind one method, so tests run offline.** Planners call `self._chat(messages, temperature)`. A test replaces it with a function that returns fixed text. `CLAUDE.md` rule 3 says tests use no LLM server and no network. Evidence: [`base.py:549-571`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/base.py#L549-L571), `tests/test_sage_repair.py:17-35`.
5. **The caller can cap the LLM calls.** `generate_plan(budget=...)` takes an object whose `take()` runs before every LLM call. If it refuses, SAGE stops between two calls and raises the caller's own exception. Evidence: [`sage.py:437-445`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/sage.py#L437-L445), [`sage.py:597-620`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/sage.py#L597-L620).

Memory has a similar plain fallback: examples are found by embedding when Chroma is installed, and by word overlap (Jaccard) when it is not ([`memory_retriever.py:258-262`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/memory_retriever.py#L258-L262), [`memory_retriever.py:312-319`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/memory_retriever.py#L312-L319)).

## Read in this order

1. [Home](index.md): the one-minute example with a scripted LLM reply.
2. [Key ideas](key-ideas.md): the eight ideas the library rests on.
3. [The planning problem](concepts/planning-problem.md): what goes in and what comes out.
4. [Action model and verifier](reference/action-model.md): the rules in point 2 above.
5. [SAGE, planning](planners/sage.md): the planner that `robot_agent` uses.
6. [Known pitfalls](pitfalls.md): what goes wrong first.

Back to the [map of all ten repos](https://mtbui2010.github.io/robot_agent/start/map/).
