import os

LINE = "I left home neatly folded and returned as a laundry avalanche with a souvenir magnet for a hat."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
