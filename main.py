import os
line = "Sorry I'm late — my elevator stopped on every floor like it was introducing me to the whole building."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
