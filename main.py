from pathlib import Path

line = "My AI edited our family photo, so Grandma is now holding a second, smaller Grandma."
output = Path("/output")
output.mkdir(parents=True, exist_ok=True)
(output / "entry.txt").write_text(line + "\n", encoding="utf-8")
