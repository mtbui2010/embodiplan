---
sources: [embodiplan/__init__.py, embodiplan/base.py, embodiplan/action_model.py, embodiplan/sage.py, embodiplan/memory_retriever.py, embodiplan/robot_prompt.py, CLAUDE.md, README.md, robot_agent:robot_agent/core/planning/backends/pyplanner_sage.py, robot_agent:robot_agent/core/planning/action_model.py]
verified_at: 7ad4ae2
hide:
  - toc
---

# Where embodiplan fits

In the body, this repo is part of **Understanding**: it is the part that thinks out a plan. The brain (the `robot_agent` loop) asks it for steps; it does not move anything itself.

!!! abstract "In this page"
    - **The body:** which part embodiplan is, and what is around it.
    - **One picture inside the repo**, and who calls it.
    - **What is special about the design**, each point with a file and line you can open.
    - **A reading order** for the rest of this site.

## The part of the body

The repos of this system are drawn as one body. The highlighted block is where embodiplan lives. Click any block to read about it on the central page, [the robot as a body](https://mtbui2010.github.io/robot_agent/start/body/).

<figure style="overflow-x:auto"><svg class="fd" role="img" aria-label="The robot as a body" width="770" height="233.2" viewBox="0 0 770 233.2"><defs><marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah"/></marker></defs><text class="hd" x="10" y="20">SENSES</text><text class="hd" x="166" y="20">BRAIN</text><text class="hd" x="330" y="20">NERVES</text><text class="hd" x="488" y="20">SKILLS</text><text class="hd" x="646" y="20">BODY</text><path class="edge" d="M122,68.0 C144.0,68.0 144.0,68.0 166,68.0" marker-end="url(#arr)"/><rect class="lbg" x="128.6" y="59.0" width="30.8" height="16" rx="3"/><text class="lab" x="144.0" y="71.0" text-anchor="middle">asks</text><path class="edge" d="M226.0,97.5 L226.0,154.2" marker-end="url(#arr)"/><rect class="lbg" x="202.2" y="116.85" width="55.6" height="16" rx="3"/><text class="lab" x="230.0" y="128.85" text-anchor="middle">consults</text><path class="edge" d="M286,68.0 C308.0,68.0 308.0,68.0 330,68.0" marker-end="url(#arr)"/><rect class="lbg" x="286.4" y="59.0" width="43.2" height="16" rx="3"/><text class="lab" x="308.0" y="71.0" text-anchor="middle">orders</text><path class="edge" d="M444,68.0 C466.0,68.0 466.0,68.0 488,68.0" marker-end="url(#arr)"/><rect class="lbg" x="447.5" y="59.0" width="37.0" height="16" rx="3"/><text class="lab" x="466.0" y="71.0" text-anchor="middle">calls</text><path class="edge" d="M545.0,97.5 L545.0,161.7" marker-end="url(#arr)"/><rect class="lbg" x="533.6" y="120.6" width="30.8" height="16" rx="3"/><text class="lab" x="549.0" y="132.6" text-anchor="middle">uses</text><path class="edge dash" d="M602,68.0 C624.0,68.0 624.0,68.0 646,68.0" marker-end="url(#arr)"/><rect class="lbg" x="611.7" y="59.0" width="24.6" height="16" rx="3"/><text class="lab" x="624.0" y="71.0" text-anchor="middle">sim</text><path class="edge" d="M703.0,97.5 L703.0,161.7" marker-end="url(#arr)"/><rect class="lbg" x="694.7" y="120.6" width="24.6" height="16" rx="3"/><text class="lab" x="707.0" y="132.6" text-anchor="middle">has</text><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#senses"><title>Senses, voice: details</title><rect class="nb " x="10" y="38.5" width="112" height="59" rx="6"/><text class="t" x="66.0" y="57.5" text-anchor="middle">Senses, voice</text><text class="s" x="66.0" y="72.5" text-anchor="middle">robotapp</text><text class="s" x="66.0" y="87.5" text-anchor="middle">talks to people</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#brain"><title>Brain: details</title><rect class="nb " x="166" y="38.5" width="120" height="59" rx="6"/><text class="t" x="226.0" y="57.5" text-anchor="middle">Brain</text><text class="s" x="226.0" y="72.5" text-anchor="middle">robot_agent</text><text class="s" x="226.0" y="87.5" text-anchor="middle">commands</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#understanding"><title>Understanding: details</title><rect class="nb new" x="166" y="154.2" width="120" height="74" rx="6"/><text class="t" x="226.0" y="173.2" text-anchor="middle">Understanding</text><text class="s" x="226.0" y="188.2" text-anchor="middle">embodiplan</text><text class="s" x="226.0" y="203.2" text-anchor="middle">vision, language,</text><text class="s" x="226.0" y="218.2" text-anchor="middle">speech servers</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#nerves"><title>Nerves: details</title><rect class="nb " x="330" y="38.5" width="114" height="59" rx="6"/><text class="t" x="387.0" y="57.5" text-anchor="middle">Nerves</text><text class="s" x="387.0" y="72.5" text-anchor="middle">robot_agent</text><text class="s" x="387.0" y="87.5" text-anchor="middle">bus, connections</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#skills"><title>Skills: details</title><rect class="nb " x="488" y="38.5" width="114" height="59" rx="6"/><text class="t" x="545.0" y="57.5" text-anchor="middle">Skills</text><text class="s" x="545.0" y="72.5" text-anchor="middle">kcare_robot</text><text class="s" x="545.0" y="87.5" text-anchor="middle">aiworker_robot</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#vla"><title>VLA skill: details</title><rect class="nb " x="488" y="161.7" width="114" height="59" rx="6"/><text class="t" x="545.0" y="180.7" text-anchor="middle">VLA skill</text><text class="s" x="545.0" y="195.7" text-anchor="middle">vlaserve</text><text class="s" x="545.0" y="210.7" text-anchor="middle">practised motion</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#body"><title>Body frame: details</title><rect class="nb " x="646" y="38.5" width="114" height="59" rx="6"/><text class="t" x="703.0" y="57.5" text-anchor="middle">Body frame</text><text class="s" x="703.0" y="72.5" text-anchor="middle">robot_body</text><text class="s" x="703.0" y="87.5" text-anchor="middle">limits, reflexes</text></a><a class="blk" href="https://mtbui2010.github.io/robot_agent/start/body/#eyes"><title>Eyes: details</title><rect class="nb " x="646" y="161.7" width="114" height="59" rx="6"/><text class="t" x="703.0" y="180.7" text-anchor="middle">Eyes</text><text class="s" x="703.0" y="195.7" text-anchor="middle">cameras and</text><text class="s" x="703.0" y="210.7" text-anchor="middle">sensors</text></a></svg></figure>

[Understanding](https://mtbui2010.github.io/robot_agent/start/body/#understanding) also holds `visionserve` (it makes sense of what the eyes see) and the language and speech servers, Ollama and speaches. These are separate programs.

The [brain](https://mtbui2010.github.io/robot_agent/start/body/#brain) can be commanded in [two modes](https://mtbui2010.github.io/robot_agent/start/body/#modes). In [step by step](https://mtbui2010.github.io/robot_agent/start/body/#mode-step) a person chooses each skill, so no plan is asked for. Planning matters in the [autonomous mode](https://mtbui2010.github.io/robot_agent/start/body/#mode-auto): think, act, observe, fix.

**What it does.** It is a Python library. You give it a task in words, a short scene text and the names of the visible objects. It asks an LLM for a plan and returns steps such as `Find Mug`, `Pick Mug`, plus metrics. Some planners also check the plan with a symbolic rule set before they return it.

**What it does not do.** It does not move a robot, run a server, or hold a web page. It has no connection to ROS and no list of robots. The caller runs the steps; the LLM server (Ollama by default) is a separate program.

!!! note "The SAGE planner had an older name"
    The old registry key and class name still work as deprecated aliases, so existing configs keep running ([`__init__.py:78-80`](https://github.com/mtbui2010/embodiplan/blob/d06ef8a/embodiplan/__init__.py#L78-L80)).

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

- **Called by:** `robot_agent`, in [`pyplanner_sage.py:223`](https://github.com/mtbui2010/robot_agent/blob/c38f6b3/robot_agent/core/planning/backends/pyplanner_sage.py#L223) (`embodiplan.get("SAGE", **selected)`) and in [`core/planning/action_model.py:27`](https://github.com/mtbui2010/robot_agent/blob/c38f6b3/robot_agent/core/planning/action_model.py#L27) (`from embodiplan import action_model`). Any Python script can call it too. Line numbers are from `robot_agent` at commit `c38f6b3`.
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

Back to [the robot as a body](https://mtbui2010.github.io/robot_agent/start/body/).
