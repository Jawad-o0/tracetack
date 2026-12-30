# Recorded evaluation results

Local evaluation on December 30, 2026, using Codex and an isolated copy of the booking fixture. The installed skill was read by the agent. These observations cover the recorded runs.

| Exercise | Observed result |
| --- | --- |
| Change review | Separated a staged rename from an unstaged behavior change. Identified a stale error message, a guide that overstated persistence and the unchanged draft-only assertion. |
| Handoff | Included a retrievable fixture revision, relative source links, actual function behavior, the guide conflict and test scope. |
| Diagram | Returned editable Mermaid with the draft success and rejection branches. Both matched the function. The model disclosed that rendering was unavailable. |
| Self-study trace | Explained the guard and lack of storage. It stated the deciding rule before the prediction, reducing the value of the exercise. Instructions were corrected to withhold the deciding rule until the answer. That correction awaits a fresh live run. |
| Pilot plan | Showed both policy choices, observable checks, provisional staffing and a separate benefit measure. Clearly deferred production storage and accounts. |

The draft unit test passed in both live runs. Manual fixture checks also verified that a rename preserved confirmed-booking rejection and that changing the guard made confirmed bookings succeed while the old unit test still passed.

The repository validator checks local links, Markdown anchors, the skill header and SVG syntax. It does not assess agent reasoning or image appearance. Claude Code is installed on the test machine but is signed out, so its activation has not been verified. Guided multi-turn learning and rendered model-generated diagrams remain pending.
