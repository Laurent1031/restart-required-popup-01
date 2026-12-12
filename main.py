import os

LINE = (
    "Restart required to finish an update you won't notice, "
    "closing 40 tabs and deleting the one unsaved paragraph you actually liked. "
    "[Restart now] [Remind me mid-presentation]"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
