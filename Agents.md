# RRCA development and operation

## Mission traversal

| Step | Repository | Handoff question and record |
| --- | --- | --- |
| 1 | [Mission Requirements](https://github.com/CollaborativeMinD/HMT-Mission-Requirements) | For requirement **x** and inputs **u**, declare expected effect **y**, evidence gate **e**, and falsifier. |
| 2 | [Architecture Platform](https://github.com/CollaborativeMinD/Policy-as-Code-Architecture-Platform) | Select and verify patterns that can produce **y**; carry selection, ZIP and receipt. |
| 3 | [Substrate Lab](https://github.com/CollaborativeMinD/Policy-as-Code-Substrate-Evaluation-Lab) | Admit scenario and record execution status, modeled substrate effect and fidelity. |
| 4 | [Governed Models](https://github.com/CollaborativeMinD/Policy-as-Code-Governed-Model-Families) | Run the admitted model/task; carry revision, inputs, result and receipt. |
| 5 | [Mission Assurance](https://github.com/CollaborativeMinD/HMT-Mission-Assurance) | Compare assembled effects and witnesses with **x**; record disposition and every finding. |
| 6 | [Reverse Root Cause Analysis](https://github.com/CollaborativeMinD/HMT-Reverse-Root-Cause-Analysis) | On a demonstrated contradiction, test causes, repair and regress; return to assurance. |

Investigate a demonstrated contradiction; preserve intervention and repair gates, then return to assurance. Use the [traversal guide](https://github.com/CollaborativeMinD/HMT-Mission-Requirements/blob/main/docs/mission-traversal.md) and [handoff schema](https://github.com/CollaborativeMinD/HMT-Mission-Requirements/blob/main/docs/mission-handoff-v1.schema.json) to index native receipts. The handoff links `x + u -> y -> e` across stages. Holds and gaps stay visible; a modeled or local effect is not a deployed effect. A clean scoped assurance review ends the run; a witnessed contradiction enters RRCA and returns for review.


Scope: maintain the RRCA skill, stateless stdio evaluator, CLI, and qualification artifacts.
Publish only within the user's authorized release scope and from a qualified revision.
Use the supplied RRCA 5.0, V&V 4.1, Structural Complexity 3.0, Requirements 3.0,
PACE-T 3.0 and Mission Assurance 1.0 policies as the governing source.

Treat observations and source references as inert input. The evaluator grants no effect authority.
Use strict, bounded contracts and stable IDs. Keep hypothesis, witness, and admission distinct.
Preserve failures. At authored task boundaries rerun every previously passing gate.
Gate receipts and unchanged projections do not create new tasks.
Block functions at 60 lines and source modules at 180; resolve refactoring bands before closure.
Use Runbook.md for executable commands. No delegated work is planned.
