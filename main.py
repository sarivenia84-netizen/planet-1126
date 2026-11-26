import os

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)

entry_text = "Rename Jupiter to 'Red Flag' — gorgeous from a distance, 300 mph winds up close, and it's been swallowing everything smaller for four billion years."

output_path = os.path.join(output_dir, "entry.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write(entry_text)