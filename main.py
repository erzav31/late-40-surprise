import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry I'm late to my own surprise party — I spent 40 minutes hiding in my car so I could surprise everyone by showing up.")
