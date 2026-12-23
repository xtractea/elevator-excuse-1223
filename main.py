"""Elevator Excuse One-Line: a tiny delay ledger that prints one excuse."""

FLOOR_STOPS = {
    3: "the lift stalled between floors",
    7: "a courier held the doors for a tower of parcels",
    9: "it then paused at every landing",
}


def assemble_excuse(stops):
    ordered = [stops[floor] for floor in sorted(stops)]
    journey = ", ".join(ordered)
    return f"Sorry I'm late: {journey}."


def main():
    excuse = assemble_excuse(FLOOR_STOPS)
    assert "\n" not in excuse and len(excuse) <= 160
    print(excuse)


if __name__ == "__main__":
    main()
