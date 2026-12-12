import os

LINE = (
    "I paid the $612 card at 9:04, felt rich for 11 minutes, "
    "then ordered $94 sushi at 9:15 to celebrate being responsible; "
    "by dessert I was financing soy sauce."
)

assert 1 <= len(LINE) <= 200
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
