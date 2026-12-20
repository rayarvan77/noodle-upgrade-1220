"""One sentence: the single upgrade that makes instant noodles sing."""

import os

SENTENCE = (
    "Whisk a spoon of miso, butter and chili crisp into the hot broth, "
    "then crown it with a jammy egg whose molten yolk turns every "
    "slippery strand into silk."
)


def serve():
    # One packet, one sentence, no garnish beyond the egg.
    bowl = SENTENCE
    assert len(bowl) <= 180
    assert bowl.count(".") == 1 and bowl.endswith(".")
    where = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(where, exist_ok=True)
    with open(os.path.join(where, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(bowl + "\n")


if __name__ == "__main__":
    serve()
