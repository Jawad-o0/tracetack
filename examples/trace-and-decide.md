# One booking, two ways to explore it

## Learn trace

A caller asks to cancel a booking. This demo starts at [the cancellation function](booking/booking.py#L4), which receives the current booking status. At [the guard](booking/booking.py#L5), predict what happens for a confirmed booking.

<details>
<summary>Reveal the two paths</summary>

A draft returns the string `cancelled`. Every other status raises a ValueError. This example contains no screen or database write, so the result we can verify is the caller's return value or exception. The [existing test](booking/test_booking.py) checks only the draft path.

</details>

## Plan decide

The [guest guide](booking/guide.md) promises that confirmed guests can cancel. The [function](booking/booking.py) rejects that request. Which policy should guests be able to rely on?

| Choice | Guest experience | Team change | How to verify |
| --- | --- | --- | --- |
| Allow confirmed cancellations | A confirmed guest can cancel. | Extend the guard and add a confirmed-booking test. | Call the function with confirmed and check that it returns cancelled. Keep the draft check. |
| Allow draft cancellations only | A confirmed guest must use a different process, if one is offered. | Correct the guide and cover the rejection. | Call the function with confirmed and check for the expected error. Keep the draft check. |

The product owner can choose the policy. Persistence and any on-screen message would need separate implementation and checks.
