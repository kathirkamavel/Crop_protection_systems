from ultralytics import YOLO
import cv2

# Load a COCO-pretrained YOLO12n model
model = YOLO("cocotrained1.pt")

# results = model.train(data="bear/data.yaml", epochs=10, imgsz=640)

results = model("deer.jpeg")

print(results)

for result in results:
    im_array = result.plot() 
    output_path = "output.jpg"
    cv2.imwrite(output_path, im_array) 

print(f"Saved result image with bounding boxes to {output_path}")
