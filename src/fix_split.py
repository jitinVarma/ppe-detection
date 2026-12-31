from pathlib import Path

DATA = Path("data/hard-hats")

def photo_name(file):
    return file.name.split(".rf.")[0]

def names_in(split):
    return {photo_name(f) for f in (DATA / split / "images").glob("*")}

def move_copies(split, protected):
    moved = 0
    for img in list((DATA / split / "images").glob("*")):
        if photo_name(img) in protected:
            label = DATA / split / "labels" / f"{img.stem}.txt"
            for file, kind in [(img, "images"), (label, "labels")]:
                target = DATA / "removed" / split / kind
                target.mkdir(parents=True, exist_ok=True)
                if file.exists():
                    file.rename(target / file.name)
            moved += 1
    print("moved out of", split, ":", moved)

move_copies("valid", names_in("test"))
move_copies("train", names_in("valid") | names_in("test"))