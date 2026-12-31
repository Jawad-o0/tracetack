# TraceTack

[![Repository checks](https://github.com/Jawad-o0/tracetack/actions/workflows/validate.yml/badge.svg)](https://github.com/Jawad-o0/tracetack/actions/workflows/validate.yml)

![Make your project make sense. TraceTack connects the guide's promise to the code and helps your team decide what needs to change.](assets/hero.svg)

Ask TraceTack in everyday language. It helps your AI assistant explain a software project, draw how it works, and show the files behind its answers.


<p align="center">
  <a href="assets/video/tracetack-vertical.mp4">
    <img src="assets/video/tracetack-vertical-cover.png" width="300" alt="Watch the 35-second TraceTack introduction: plan a feature, document its flow and check what does not agree." />
  </a>
  <br />
  <strong><a href="assets/video/tracetack-vertical.mp4">▶ Watch TraceTack in 35 seconds</a></strong>
  <br />
  Planning, clear docs and a real example — with voiceover and captions.
</p>

Try this in Codex after [installation](#set-up-tracetack):

```text
$tracetack /check can guests cancel a booking?
```

**[Try the demo](#can-you-spot-the-missing-test)** · **[Choose a mode](#five-things-you-can-ask)** · **[Install](#set-up-tracetack)** · **[Contribute](CONTRIBUTING.md)**

## Can you spot the missing test?

A guest wants to cancel a confirmed booking. The help guide promises they can. The automated check shows a green tick. **What would you tell the guest?** Pick an answer to reveal what TraceTack can trace.

<details>
<summary>Yes, the guide says they can cancel.</summary>

That is the promise in the [guide](examples/booking/guide.md). The [cancellation rule](examples/booking/booking.py) rejects a confirmed booking. The guest would get an error.
</details>

<details>
<summary>Yes, the check passed.</summary>

The [test](examples/booking/test_booking.py) tries cancelling a draft. It never tries a confirmed booking. Both the green tick and the guest's complaint can be true.
</details>

<details>
<summary>The app will refuse. We need to decide what guests should be promised.</summary>

Exactly. If confirmed bookings should be cancellable, update the rule and test that case. If only drafts qualify, correct the guide and test the rejection. TraceTack can show the team where to look. The team owns the policy decision.

[See the finished handoff and diagram](examples/booking-handoff.md)
</details>

## Five things you can ask

| When you want to… | Try saying… | Mode |
| --- | --- | --- |
| Explain a feature to a teammate | “Write a short booking guide for the person answering customer calls.” | `/doc` |
| See how something works | “Draw what happens when a guest tries to cancel.” | `/diagram` |
| Check a promise | “Does our cancellation guide match what the app allows?” | `/check` |
| Learn how people build software | “Teach me how the booking rule works. Assume I’m new. Ask me one question at a time.” | `/learn` |
| Decide what a small team can build | “Two of us have one week to reduce cancellation calls. What should we try first?” | `/plan` |

For the first three, open the project folder you want your assistant to read. For learning and planning, an idea is enough to start. You can ask for explanations in your own language, including Roman Urdu.

### Two questions to try with your team

- **Learning?** Type `$tracetack /learn trace cancel a booking`. Follow the action to the line that decides the outcome, then predict what a confirmed guest would see.
- **Deciding what to build?** Type `$tracetack /plan decide should confirmed guests be able to cancel?`. Compare what each choice means for the guest, the team and the test that proves it works.

[Preview the walkthrough and decision card](examples/trace-and-decide.md)

### When the project changes

Try `$tracetack /check since handoff` on a guide created with a source revision. TraceTack compares the rule you documented with the code you have today. A renamed file may need a new link. A new cancellation policy may need a different sentence and a new test. You can try both cases in the [maintainer exercises](evaluations/README.md).

## Set up TraceTack

TraceTack is a **skill**: a folder of instructions that an AI assistant can follow. To use it on your own work, you need **Codex** or **Claude Code** set up on your computer and access to the project you want to explore. Reading the examples on this page is free and requires no installation.

<details>
<summary><strong>Download and install without terminal commands</strong></summary>

1. On this GitHub page, select **Code → Download ZIP**. Extract the ZIP. Open the extracted folder and find the folder containing `SKILL.md`.
2. Rename that folder `tracetack`. Copy the **whole folder**, including its examples and references.
3. Open your home folder. On macOS use **Finder → Go → Home** and press **Command + Shift + .** to show hidden folders. On Windows enter `%USERPROFILE%` in File Explorer’s address bar.
4. For **Codex**, place `tracetack` inside `.agents/skills`. For **Claude Code**, place it inside `.claude/skills`. Create the parent folders if needed. The final path ends in `skills/tracetack/SKILL.md`.
5. Start a new assistant session and follow **Your first question** below. To update a downloaded copy later, replace it with a freshly extracted copy.

</details>

<details>
<summary><strong>Install with Git on macOS or Linux</strong></summary>

Open Terminal and run:

```sh
git clone https://github.com/Jawad-o0/tracetack.git
cd tracetack
```

For **Codex**:

```sh
mkdir -p ~/.agents/skills
ln -s "$PWD" ~/.agents/skills/tracetack
```

For **Claude Code**:

```sh
mkdir -p ~/.claude/skills
ln -s "$PWD" ~/.claude/skills/tracetack
```

Keep the cloned folder in place. The link points your assistant to it. To update later, run `git pull --ff-only` inside the clone. If the install command says the destination already exists, check which copy is installed before replacing it.

</details>

### Your first question

Start a new session in your assistant. When it asks which project to open, choose the **examples/booking** folder inside your TraceTack download. Paste the line for your assistant **into its chat box**:

| Assistant | Paste this |
| --- | --- |
| Codex | `$tracetack /check Can a guest cancel a confirmed booking? Explain it in plain English.` |
| Claude Code | `/tracetack /check Can a guest cancel a confirmed booking? Explain it in plain English.` |

Look for an answer that identifies the disagreement and points you to both files. Then try the same question in your own project. The words after TraceTack’s name are yours to change. The five modes work inside TraceTack’s prompt.

## Every explanation starts with evidence

A useful answer points to the project file behind a claim. If TraceTack finds a test, it should say what that test covers. If it reports that a test **passed**, it should identify the run that produced that result. Where the files disagree about a business decision, you or your team decide which behavior you want.

**Go further:** [Finished guide and diagram](examples/booking-handoff.md) · [One-week pilot example](examples/learning-and-planning.md#plan) · [Drawing rules](references/diagrams.md) · [How the five modes work](SKILL.md)

Built by [Jawad Ali](https://github.com/Jawad-o0). Have an example where TraceTack missed a rule or asked a confusing question? [Open an issue](https://github.com/Jawad-o0/tracetack/issues) with a small example you can share publicly.

## A finding you can reproduce

In a recorded Codex review, TraceTack caught a cancellation message that still described the old rule and a passing test that covered only drafts. It also noticed that the guide promised a saved change while the function only returned a value.

[Read the exact prompt and saved response](evaluations/review/README.md). The example includes the changed code, its test and a command to run it yourself.

The badge above checks repository links, skill metadata, SVG syntax and the two example test suites. Agent behavior is documented separately in the recorded evaluation.

## What has been verified

The included Python example runs locally. A live Codex review identified a renamed file, a changed cancellation rule and the limits of the existing test. A second live Codex run produced a source-linked handoff, a diagram, a self-study trace and a pilot decision card. The diagram was checked against source without rendering. The lesson revealed its rule too early, so its instructions were tightened after review. Guided conversation behavior after that correction and Claude Code activation remain unverified.

TraceTack is free under the [MIT license](LICENSE). Your assistant's own access and usage charges apply. Project files are read through the assistant you use, so its data settings apply too.

[Contribution guide](CONTRIBUTING.md) · [Evaluation exercises](evaluations/README.md)
