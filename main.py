# The Moon's review of Earth, v2 — a sharper verdict than the old entry.

# The Moon does the heavy lifting (tides, twice a day, for four billion
# years) and gets no thanks — only one species staring back and calling
# the whole arrangement romantic. Keep it under the 140-character cap.
review = (
    "I haul your oceans around twice a day, and the only thanks I get "
    "is one species staring back and calling it romance."
)

# A review this short should be checked, not trusted on vibes alone.
assert len(review) <= 140, "review must fit in 140 characters"


def publish():
    """Print the review exactly as written."""
    print(review)


if __name__ == "__main__":
    publish()
