"""A tiny excuse generator for elevator-related lateness."""

BEATS = {
    "apology": "Sorry I'm late —",
    "culprit": "the elevator gave every single floor a personal tour,",
    "punchline": "then dropped my dignity off one stop before me.",
}


def build_excuse() -> str:
    excuse = " ".join(BEATS.values())
    return " ".join(excuse.split())


if __name__ == "__main__":
    print(build_excuse())
