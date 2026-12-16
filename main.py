from pathlib import Path

ENTRY = 'My GPS said "recalculating" so many times I assumed we were both lost and stopped to comfort it.'

def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
