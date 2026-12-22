import os
line = 'Single, cold, full of leftovers and commitment issues: I open up often, but everything inside expires if you wait too long.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line.strip())
print(line.strip())
