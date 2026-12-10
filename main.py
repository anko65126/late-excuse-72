import os

EXCUSE = (
    "I left on time. The elevator stopped at all 14 floors for one "
    "man, who got back in because he forgot he lived there."
)


def emit_line(text):
    folder = "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    emit_line(EXCUSE)
