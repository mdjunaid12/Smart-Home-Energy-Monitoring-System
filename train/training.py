from ultralytics import YOLO

model =YOLO('yolov8n.pt')
model.train(
    data='dataset\data.yaml',
    epochs=100,
    imgsz=640,
    patience=50,
    optimizer='Adam',
    device=0
)