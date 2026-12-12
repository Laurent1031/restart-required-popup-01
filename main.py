import os

LINE = (
    "Restart required to install an update you won't notice, "
    "closing 40 tabs and the one unsaved paragraph you actually liked. "
    "[Now] [In 10 minutes, mid-presentation]"
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
