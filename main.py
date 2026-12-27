from pathlib import Path

LINE = (
    "I let my chicken instant noodles go cold drafting six replies "
    "to vanishing dots — now even my unsent messages get left on read."
)

def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
