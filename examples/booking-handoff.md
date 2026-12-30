# What happens when a booking is cancelled?

For a maintainer changing cancellation rules, the entry point is [cancel(status)](booking/booking.py). A draft returns the string `cancelled`. Every other input raises `ValueError`. The caller is responsible for any persistence.

```mermaid
flowchart TD
    A["Call cancel(status)"] --> B{"Is status draft?"}
    B -->|Yes| C["Return cancelled"]
    B -->|No| D["Raise ValueError"]
```

Both branches follow the guard in [booking.py](booking/booking.py). The [booking guide](booking/guide.md) also promises cancellation for confirmed bookings. Someone relying on the guide would encounter an exception. The [unit test](booking/test_booking.py) exercises the draft branch only.

**Open decision.** Should guests be able to cancel a confirmed booking? If yes, update the guard and add a test asserting the returned value. If only drafts qualify, update the guide and add a test asserting rejection. Decide the business rule before changing either source.
