import os

LINE = (
    "Day seven, no water. I'm legally a raisin now, "
    "with a grudge, a phone, and your address."
)

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(LINE + "\n")
