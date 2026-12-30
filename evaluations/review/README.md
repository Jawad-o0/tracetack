# A passing test missed the changed rule

This is one recorded Codex review on December 30, 2026 using the TraceTack instructions that were published in commit 48aacd3. The isolated baseline was b133f122. Its booking function accepted drafts only. We renamed booking.py to policy.py and allowed confirmed bookings while keeping the existing assertion.

## Exact prompt

> $tracetack /check Compare booking cancellation against HEAD and the current working copy. What changed and what does the existing test establish?

## Inspect the evidence

- [The change shown to the agent](change.diff)
- [The resulting implementation](fixture/policy.py)
- [The existing test](fixture/test_booking.py)
- [The promise in the guide](fixture/guide.md)
- [The saved response](output.md)

The review identified the stale draft-only error text, the guide's unsupported persistence claim, and the test's limited coverage. It also ran the draft test successfully. This is one observed result on a small Python example. It establishes neither performance on large projects nor consistency across models.

## Try the same inputs

From the TraceTack repository root, run the following command. Python 3 is required.

```sh
python3 -B -m unittest discover -s evaluations/review/fixture -v
```

The test passes. Read its assertion and ask whether it checks the confirmed case.

To reproduce the review setup in a separate temporary repository, copy the three fixture files. First rename policy.py to booking.py, update the test import and restore the guard to reject every status except draft. Commit that baseline. Then apply the changes in change.diff, stage only the file rename, and run the prompt above. Exact prose will vary between agent runs. Judge whether the specific findings are supported.

The review file contains the actual final response. Local machine paths were replaced with relative source links for publication.
