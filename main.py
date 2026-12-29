import os

SENTENCE = (
    "Sorry, Dana, Father Miguel blessed the hallway Tuesday and found "
    "us possessed, so the house answers to God and you are the demon."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("you are the demon.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
