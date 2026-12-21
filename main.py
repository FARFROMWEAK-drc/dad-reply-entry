import os

TEXT = "New phone? Cool. Call the guy who pays your bill. (Spoiler: me.) -Dad"

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8', newline='') as f:
    f.write(TEXT)
