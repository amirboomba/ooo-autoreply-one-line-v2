from pathlib import Path

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text("I'm out today. Your email is safe with the intern I trained in 2019 to fear my out-of-office reply.", encoding="utf-8")
