import os
os.makedirs("/output", exist_ok=True)
# revision: exact time + price ledger
line = "Monday drip's slow because at 6:03 I sold your 9 a.m. slot to the kettle for two sugars; she hosts now, I just steam."
with open("/output/entry.txt", "w", encoding="utf-8") as fh:
    fh.write(line)
print(len(line))
