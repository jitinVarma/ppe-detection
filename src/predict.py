from pathlib import Path
from ultralytics import YOLO

# make the outputs folder if it doesn't exist
Path("outputs").mkdir(exist_ok=True)

# 1. load the pretrained model
model = YOLO("yolo26n.pt")

# 2. run it on every image in samples/
results = model("samples", conf=0.25)

# 3. go through the results, one per image
for r in results:
    name = Path(r.path).name                # e.g. "img1.jpg"

    for box in r.boxes:                     # one box per detected object
        class_id = int(box.cls[0])          # a number, e.g. 0
        label = model.names[class_id]       # number -> word, e.g. "person"
        confidence = float(box.conf[0])     # how sure it is, 0 to 1
        print(name, label, round(confidence, 2))

    r.save(filename=f"outputs/{name}")  