"""Small example of the booking cancellation policy."""


def cancel(status):
    if status != "draft":
        raise ValueError("Only draft bookings can be cancelled")
    return "cancelled"
