from pathlib import Path

base_dir = Path(__file__).resolve().parent
source = base_dir / "line.txt"

output_dir = Path("/output")
if not output_dir.is_dir():
    output_dir = base_dir / "output"
output_dir.mkdir(parents=True, exist_ok=True)

data = source.read_bytes().rstrip(b"\n") + b"\n"

(output_dir / "entry.txt").write_bytes(data)
