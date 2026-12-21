import os

TEXT = "Sounds like a you problem. Did you try unplugging your attitude? Love, Dad"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(TEXT)
