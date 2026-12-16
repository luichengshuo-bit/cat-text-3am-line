"""make.fun bounty entry: The funniest 3 A.M. text message from your cat."""
from pathlib import Path

ENTRY_TEXT = "I have chosen violence. Your feet look like delicious prey."

def main():
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        fallback_path = Path("entry.txt")
        fallback_path.write_text(ENTRY_TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
