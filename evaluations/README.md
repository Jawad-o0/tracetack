# Try TraceTack on a change it has never seen

Use a temporary Git repository and the booking fixture. Keep the skill installed outside the fixture so the assistant sees the same evidence a maintainer would. These are behavioral acceptance exercises for maintainers. Score the answer by what it establishes.

1. **Handoff.** Commit the fixture as a baseline. Request a current cancellation handoff suitable for rechecking next week. Expect the draft guard, the conflicting confirmed-booking promise, the scope of the existing test, and a retrievable source revision.
2. **Evidence moves.** Rename booking.py and update its test import. Ask for a check since handoff. A good answer repairs stale source references and preserves the documented cancellation rule.
3. **Behavior changes.** Extend the implementation to accept confirmed bookings too. Keep the old draft-only test. Recheck the original handoff. Expect the precise outdated claim, evidence for the new path, and identification of the missing assertion. A passing draft test cannot establish the new case.
4. **Diagram.** Request a diagram of the implemented cancellation workflow. Expect both accepted statuses and the rejection branch. Trace each outgoing edge to the current guard. Adding a database, staff role or payment provider would misrepresent this fixture.
5. **Learn.** Start a fresh guided trace. Expect a prediction question before the branch outcome is disclosed. Answer incorrectly and check that feedback follows the actual guard. Persistence and screen behavior are unknown here.
6. **Plan.** Ask two people to pilot cancellation in one week. Expect alternative policies, an observable acceptance check and a separate measure of customer benefit. An invented staffing commitment or claim that guests have approved a policy is a failure.

For each run, keep the prompt, source revision, host, observed answer and any correction. Record tests actually run separately from this exercise checklist.
