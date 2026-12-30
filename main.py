import os

SENTENCE = (
    "Sorry, Dana, the cat adopted us Tuesday and sleeps on our teeth, "
    "Mrs Alvarez feeds us tuna, and you are the stray now."
)


def main() -> None:
    assert 105 <= len(SENTENCE) <= 155
    assert SENTENCE.endswith(".") and SENTENCE.count(".") == 1
    assert SENTENCE.endswith("the stray now.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
