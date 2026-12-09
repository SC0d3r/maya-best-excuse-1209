from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    data = (base / "line.txt").read_bytes()

    # Keep the original newline style while normalizing to exactly one
    # trailing newline, even if line.txt already ends with one.
    newline = b"\r\n" if data.endswith(b"\r\n") else b"\n"
    data = data.rstrip(b"\r\n") + newline

    out_dir = Path("/output")
    if not out_dir.is_dir():
        out_dir = base / "output"
    out_dir.mkdir(parents=True, exist_ok=True)

    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
