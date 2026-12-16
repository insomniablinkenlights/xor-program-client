from pathlib import Path

p = Path("")

q = p / "stuffhere"

files = [x for x in p.iterdir() if not x.is_dir()]

for file in files:
    print(file)
    with file.open() as f:
        lines = f.readline()
        for line in lines:
            print(line)

