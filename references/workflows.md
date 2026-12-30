# Field guide

## Document a feature

Choose the reader's task before the headings. A maintainer needs the entry point, dependencies and failure path. An operator needs the trigger, visible status and recovery action. A first-time user needs prerequisites, steps and an observable result. Link a symbol or assertion where an important claim is made.

For an SRS request, distinguish the business objective (why), functional requirements (observable actions and rules), and quality requirements (conditions and measurable targets). Mark unconfirmed targets as proposals. Give each material rule an acceptance example with a starting condition, action and expected outcome. Use stable requirement identifiers if the project already has them. Finish by asking whether a reader could reproduce one outcome from the handoff alone.

## Check for drift

Start with a falsifiable claim. Identify its documented intent, code path, controlling configuration, test assertion and available execution record. A passing test for draft cancellation says nothing about confirmed bookings. Call out that limit beside the claim.

For a branch review identify the base and head and check local edits separately. For a historical handoff use its recorded revision when available. Follow renamed symbols and affected callers. Treat file changes as leads. A rename with identical behavior can leave the guide accurate. If the baseline is missing, inspect the current state and mark historical changes unknown. A finding should tell a teammate what to change, where, and what example would verify the correction.

For test selection, use representative inputs for groups, values around a limit for boundaries, combinations for rules with several conditions, and permitted and rejected events for lifecycle changes. Separate confirmation of a specific fix from regression checks of related working paths.

## Teach through an example

Pick a starting point from the learner's question. For a beginner, use an actor, an action and a visible result before naming abstractions. Define a concept in one sentence, point to an instance in code, and ask for a prediction. Give feedback on the first incorrect step in their reasoning. In guided mode allow the learner to answer before revealing the trace.

For design, ask which responsibility would change. For testing, ask which assertion could fail. For requirements, offer two plausible interpretations and ask what observation would distinguish them. Close a lesson with one new variation the learner can solve independently. Keep identifiers in their original language when explaining in translation.

## Plan a pilot

Capture the first user, their current workaround and the smallest complete journey they could try. A product hypothesis predicts a benefit. An acceptance criterion describes an observable system outcome. For example, fewer cancellation calls is a hypothesis. A cancelled booking staying cancelled after reopening is a criterion.

Identify the uncertainty that could change the plan. State a provisional assumption and who can resolve it. Give the sequence of dependent tasks and a feasible role split for the actual team. Effort measures labor and duration measures elapsed time: parallel tasks require separate capacity. Use a range or explicit assumption when capacity is unknown. Close with a demo case, an exception, a way to measure user benefit and the decision that the evidence will inform.
