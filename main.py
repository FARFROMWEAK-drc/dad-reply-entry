import os

TEXT = "Noted. I'll file that under 'things you can buy with your own money.' Love, Dad"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(TEXT)
