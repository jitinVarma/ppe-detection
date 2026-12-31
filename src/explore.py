from pathlib import Path

labels_folder = Path("data/hard-hats/train/labels")
files = sorted(labels_folder.glob("*.txt"))

counts = {0: 0, 1: 0}

for file in files:
    text = file.read_text()
    for line in text.splitlines():
        parts = line.split()
        class_id = int(parts[0])
        counts[class_id] = counts[class_id] + 1

print("Hardhat:", counts[0])
print("NO-Hardhat:", counts[1])