#runned in google collab because of CPU usage

from ultralytics import YOLO

model = YOLO("yolo26s.pt")

model.train(
    data='dataset.yaml',
    epochs=100,
    patience=15,
    batch=8,
    imgsz=768,
    workers=6,
    optimizer='AdamW',
    mosaic=1.0,
    mixup=0.1,
    fliplr=0.5,
    degrees=10.0,
    scale=0.5,
    hsv_h=0.015,
    hsv_s=0.7,
    hsv_v=0.4,
    weight_decay=0.0005,
    close_mosaic=10,
    val=True,
    device=0
)