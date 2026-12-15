import os

# Joke: Friday deploys don't ship features, they ship weekend incidents.
# The "extra steps" twist frames the deploy as a needlessly formal way
# to ruin your own weekend, which is the real pain every dev recognizes.
ENTRY = "Deploying on Friday is just pre-booking your weekend panic for 5:01 p.m., rollback plan you'll ignore included."


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry length {len(ENTRY)} out of range 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
