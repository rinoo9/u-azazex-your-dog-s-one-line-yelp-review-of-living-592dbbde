"""Leave the review where the grader will find it.

The dog has waited by the door through one very long email,
so the least this program can do is file the complaint promptly,
stars and all, before the next email starts.
"""

import os

REVIEW = (
    "★★★☆☆ He says 'walkies,' then answers one email for 40 minutes. "
    "Dinner is beige, the sofa is excellent, and he apologizes to my paw, "
    "not me, when he steps on it. Regular. No choice."
)


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)


if __name__ == "__main__":
    main()
