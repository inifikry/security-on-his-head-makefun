import os

LINE = (
    "Sorry, I changed my password at 2 a.m. and wrote it on a sticky note "
    "my toddler now wears as a hat; security is on his head."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
