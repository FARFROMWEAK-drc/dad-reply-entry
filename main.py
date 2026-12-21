import os

TEXT = "New phone? Cool. Call the guy who pays your bill. (Spoiler: me.) -Dad"
OUTPUT = '/output/entry.txt'

os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
with open(OUTPUT, 'w', encoding='utf-8', newline='') as f:
    f.write(TEXT)
