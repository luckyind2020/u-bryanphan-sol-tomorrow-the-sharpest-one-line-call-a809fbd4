"""SOL Tomorrow: The Sharpest One-Line Call.

The program reads the single call stored beside it, validates it against
the 160-character gate, and writes it to /output/entry.txt.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 160


def read_call() -> str:
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    return " ".join(text.split())


def validate(call: str) -> str:
    if not call:
        raise ValueError("call is empty")
    if len(call) > LIMIT:
        raise ValueError(f"call is {len(call)} chars, over {LIMIT}")
    if not call.endswith("."):
        raise ValueError("call must end as a complete sentence")
    if any(ord(ch) < 32 for ch in call):
        raise ValueError("call holds a control character")
    return call


def deliver(call: str) -> Path:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(call, encoding="utf-8")
    return out


def main() -> None:
    call = validate(read_call())
    deliver(call)
    print(call)


if __name__ == "__main__":
    main()
