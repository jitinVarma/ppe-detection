from pathlib import Path

names = {}
for s in ["train", "valid", "test"]:
    files = list(Path(f"data/hard-hats/{s}/images").glob("*"))
    names[s] = {f.name.split(".rf.")[0] for f in files}
    print(s, len(files))

print("train/valid overlap:", len(names["train"] & names["valid"]))
print("train/test overlap:", len(names["train"] & names["test"]))


import cv2

def load(split, name):
    file = [f for f in Path(f"data/hard-hats/{split}/images").glob("*")
            if f.name.split(".rf.")[0] == name][0]
    return cv2.resize(cv2.imread(str(file)), (400, 400))

shared = sorted(names["train"] & names["test"])
for i, name in enumerate(shared[::30]):
    pair = cv2.hconcat([load("train", name), load("test", name)])
    cv2.imwrite(f"outputs/pair_{i}.jpg", pair)