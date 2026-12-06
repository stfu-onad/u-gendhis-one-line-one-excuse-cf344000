"""One Line, One Excuse — writes the entry to /output/entry.txt."""

import os

ENTRY = "The final boss escaped QA, unionized the NPCs, and is now holding the release date hostage until we fix his hitbox."

def main():
    assert len(ENTRY) <= 200, "entry exceeds 200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
