"""Small example of the booking cancellation policy."""


def cancel(status):
    if status not in ("draft", "confirmed"):
        raise ValueError("Only draft bookings can be cancelled")
    return "cancelled"
