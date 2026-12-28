import os

LINE = "Please cover your food: whoever redecorated me with last Tuesday's curry is still, legally, a suspect in this office."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
