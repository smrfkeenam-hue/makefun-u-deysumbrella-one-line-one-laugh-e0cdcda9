import os

# One-line joke entry: a single line, 1-140 chars, no trailing newline.
ENTRY = "I told my plants I'd be gone a week. They've already started a group chat about the will."

out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)
