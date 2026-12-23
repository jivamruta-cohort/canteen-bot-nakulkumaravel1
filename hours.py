"""When the canteen is open. Hours use the 24-hour clock: 9 is 9 am, and 17 is 5 pm."""

OPENS = 9      # 9 am
CLOSES = 17    # 5 pm


def is_open(hour):
    return OPENS <= hour < CLOSES


def answer(question):
    return "Open" if is_open(int(question)) else "Closed"
