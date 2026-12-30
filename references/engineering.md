# Engineering decisions in a small project

Use the user's decision to select the relevant questions. A founder choosing a cancellation policy needs two customer outcomes and their costs. A maintainer releasing the change also needs evidence about stored bookings and existing callers.

| Signal in the project | What to inspect or decide | What would settle it? |
| --- | --- | --- |
| Two stakeholders describe different promises | Identify who experiences the difference and who owns the policy. Translate each option into one observable acceptance example. | The owner selects the intended outcome for the disputed case. Record the decision against the reviewed version. |
| A requirement says “fast” or “easy” | Ask which task matters, under what conditions and what users would accept. Label any suggested threshold as provisional. | A timed or observed task under agreed conditions. |
| Components keep changing together | Locate the responsibility that varies and its callers. Compare the smallest local change with introducing a stable interface. Explain the cost to the team. | A representative change can be made while preserving caller behavior. Use an adapter for an actual contract mismatch, a strategy for variable behavior, or ordinary functions when sufficient. |
| An action depends on role, ownership or state | Trace the actor, particular resource, state guard and enforcing component. Check another entry point if the same action is reachable there. | One permitted case succeeds and a denied case leaves protected data unchanged. |
| A request writes data or calls an external service | Identify when state becomes durable and how duplicates, partial completion or retries affect the user. | A repeat request or controlled failure in a local test produces the agreed outcome. A mock can establish caller behavior only within its contract. |
| A small team has a deadline | Pick a complete journey they can demonstrate. Identify the dependency controlling the finish date and what can be deferred if it slips. | An owner can run the normal and exception paths within the pilot scope. |
| A release uses AI output or human approval | Separate source data, generated output and the version the reviewer approved. Inspect how the system handles a material change after approval. | A stale approval is handled according to the agreed rule and evaluation records identify the inputs and versions reviewed. |
| A change affects existing users or persisted records | Inspect compatibility, migrations and previous side effects. Describe the smallest release or recovery decision that addresses the actual risk. | A representative existing record survives the change. Identify which already-completed effects need separate recovery. |

For a consequential architecture choice, record the selected option, the best realistic alternative, the reason and the cost of being wrong. For a one-off design explanation, a sentence can be enough. Reserve a separate architecture decision record for a choice future maintainers will need to revisit.
