import os

ENTRY = "Great graphics and snacks, but the mandatory sleep update and random back pain in my thirties feel like downloadable content nobody asked for. \u2605\u2605\u2605\u2605\u2606"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
