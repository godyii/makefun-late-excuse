from pathlib import Path

ENTRY = "Sorry I'm late - my elevator stopped at every floor to introduce me to neighbours I now owe small talk."

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
