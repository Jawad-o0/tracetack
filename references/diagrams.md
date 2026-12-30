# Drawing a feature somebody can verify

Write down the question the picture answers. Choose one level of detail and identify the feature boundary before choosing shapes. Use the same names in the diagram, handoff and code links.

| View | Drawing rules | Check before delivery |
| --- | --- | --- |
| Context | Draw the entire system once. Place external roles or services around it. Label each flow with the data exchanged. | Every external participant crosses the chosen boundary. Internal stores belong in a component view. |
| Use case | Actors are roles outside the box. Use verb phrases for goals inside. Use associations for participation. In formal UML, include points from the base to required reused behavior, extend from the conditional extension to the base. | A reader can identify who achieves which goal without interpreting a time sequence. |
| Domain or design class | Use business concepts for a domain view. Add operations, types and dependencies for a software design view. Put multiplicities at association ends. Reserve composition for an established ownership and lifecycle relationship. | Read each association in both directions. Mark unknown cardinality in the accompanying note. |
| Sequence | Order lifelines by first interaction, with time running downward. Label messages by operation and significant input. Use alt for alternatives, opt for an optional path, and loop for repetition. | Follow each branch to the caller-visible result. Include an external service only when the selected path calls it. |
| Activity | Use actions named with verbs. Label decisions with guards. A merge reunites alternatives. Use a fork and join for actual parallelism and synchronization. | Walk one success and one meaningful exception from trigger to outcome. |
| State machine | Follow one entity. Name stable states, then label transitions with the event and applicable guard. Add a final state only where the lifecycle really ends. | A rejected event usually leaves state unchanged. Describe the rejection without inventing a new persisted state. |
| Component or deployment | Show responsibilities and interfaces for architecture. Show runtimes, hosts and deployed components for deployment. Label boundaries and dependencies using configuration or design evidence. | A package import alone cannot establish a production network connection. |

## Layout and delivery

Choose a consistent reading direction. Arrange the common path first and place exceptions beside the decision that causes them. Shorten long labels before shrinking text. Split a crowded picture at a named boundary and keep matching names across views. Label a branch on its edge and use text or line style so its meaning survives grayscale. Give the figure a descriptive heading and a one-sentence text equivalent.

For Markdown handoffs, provide editable Mermaid where it expresses the requested semantics. For formal UML use a notation that can express the requested relationships, such as PlantUML for use cases. Use the project's renderer and inspect the rendered result at the intended width if available. Check arrowheads, crossing lines, clipped labels, overlapping participants and alternate branches. Syntax success alone establishes parsing. If visual inspection is unavailable, say so. Avoid sending private source to a hosted renderer without permission.

Finish with a compact source map for each material decision. Explicitly mark design proposals and unconfirmed relationships.
