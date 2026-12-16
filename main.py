from pathlib import Path

joke = "I asked my calendar for a day off. It said, “I'm booked.”"
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(joke, encoding="utf-8")
