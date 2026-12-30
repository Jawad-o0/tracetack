# Repin

Turn a working feature into a handoff a teammate can verify. Ask your coding agent for a guide, an editable diagram, or a check of what the docs say against what the application does. Learners can work through a real feature one decision at a time. Small teams can turn an idea into a testable first release.

## Install from a clone

Run `git clone https://github.com/Jawad-o0/repin.git` and then `cd repin`. From inside the resulting repin directory, run one command for your agent (macOS or Linux).

| Agent | Install for your user | Example prompt in the project you want to document |
| --- | --- | --- |
| Codex | `mkdir -p ~/.agents/skills && ln -s "$PWD" ~/.agents/skills/repin` | `$repin doc how bookings are cancelled for a new teammate` |
| Claude Code | `mkdir -p ~/.claude/skills && ln -s "$PWD" ~/.claude/skills/repin` | `/repin diagram the booking cancellation workflow` |

Start a new agent session in your target project. The link points to your clone, so pulling updates updates the installed skill. If a link already exists, inspect its target before changing it. On systems where symlinks are unavailable, copy the repo folder to your agent's skills directory under the name repin. Other agents that can read Markdown instructions can use [SKILL.md](SKILL.md) directly.

Inside the Repin prompt you can write `/doc`, `/diagram`, `/check`, `/learn` or `/plan`. For example, type `$repin /check booking cancellation` in Codex. These are modes of one skill. The host controls which top-level slash commands appear in its menu.

## Try it in two minutes

Open [examples/booking](examples/booking) as your agent's project. Try these prompts individually using the invocation above.

| Mode | Prompt | What to inspect |
| --- | --- | --- |
| check | Check the cancellation guide against code and tests. | The guide allows cancellation of confirmed bookings. The implementation rejects them. The existing test exercises only draft bookings. |
| doc | Write a handoff for the current cancellation behavior. | The handoff should explain the exception, cite the function and flag the guide conflict. The author of the business rule decides which behavior is intended. |
| diagram | Draw the implemented cancellation workflow. | The editable diagram should show both the draft success path and rejection path, with links to their source. |

Run the included example test from the repository root with `python3 -m unittest discover -s examples/booking`. It passes even though the guide conflicts with the implementation. That discrepancy is the point of the demo.

See the [worked feature handoff and diagram](examples/booking-handoff.md), [diagram notation and layout guide](references/diagrams.md), and [mode-specific review criteria](references/workflows.md).

## Learn or plan a feature

**Learning software engineering?** Try `$repin /learn walk me through booking cancellation as a beginner`. Predict what happens to a confirmed booking, inspect the rule in code, and design a test for the branch the existing suite misses. Ask for plain English or Roman Urdu. For a self-guided run, use the [booking exercise](examples/learning-and-planning.md#learn).

**Planning with a small team?** Try `$repin /plan two of us have one week to reduce phone calls about cancellations`. Repin turns the brief into one user journey, acceptance criteria, a division of work and a way to find out whether the feature actually helped. An idea is enough to start. See the [sample first release](examples/learning-and-planning.md#plan).

## Use on your own project

Try “check this branch for outdated release instructions” or “diagram who calls whom during checkout.” Include an audience or desired output path if you have one. Repin uses the agent's existing repository access. A model and a compatible agent are required. Source inspection alone cannot confirm runtime behavior.

Built by Jawad Ali. Contributions are welcome, especially small reproducible examples where a handoff misses a rule, cites the wrong source, or asks an unnecessary question.

[MIT license](LICENSE)
