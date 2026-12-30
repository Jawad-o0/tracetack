# One feature seen from two roles

## Learn

Predict the result of cancelling a draft booking. Now predict the result for a confirmed booking. The [guide](booking/guide.md) and the [implementation](booking/booking.py) give different answers for one of these.

From the repository root run:

```sh
cd examples/booking
python3 -c 'from booking import cancel; print(cancel("draft"))'
python3 -c 'from booking import cancel; print(cancel("confirmed"))'
```

The first call prints `cancelled`. The second raises `ValueError`. Read the [existing test](booking/test_booking.py). It covers only the first call. Before adding a test for the second, ask the owner which rule guests should be promised. If confirmed bookings must remain locked, which exception would you assert? If guests should be allowed to cancel them, what should the function return?

## Plan

Sample brief: two people have one week to reduce calls from guests who need to cancel a booking. The following is a proposed pilot.

**Open decision.** Can guests cancel a confirmed reservation themselves? The business owner decides before the team promises this on screen. Start with draft cancellation if the owner confirms that scope.

**First journey.** A guest opens their own draft booking, cancels it and sees the new status on reopening it. Defer refunds and notifications. The existing example function covers the transition. Guest identity, storage and the screen are proposed work.

**Acceptance.** A guest cancelling their own draft sees a persisted cancelled status. A different guest cannot cancel that booking and its status stays unchanged.

**Delivery.** Both teammates agree on the rule and expected outcomes first. One can implement ownership checks and persistence while the other builds the screen against the agreed response. Together they demonstrate both outcomes using separate sample accounts.

**Product question.** Did the feature reduce calls? Compare cancellation-related calls per eligible booking before and during the pilot. Record booking counts and ask callers what prevented self-service. A passing demo establishes functional behavior. Call data helps the team decide whether to expand the pilot.
