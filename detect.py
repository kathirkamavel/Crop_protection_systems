import time
import cv2
from ultralytics import YOLO

# Load the YOLO model
model = YOLO("cocotrained1.pt")

# Define animal categories
domestic = ["cat", "dog", "horse", "sheep", "cow"]
wild = ["elephant", "bear", "zebra", "giraffe", "horse"]

def startVideo():
    cap = cv2.VideoCapture(0)
    TARGET_FPS = 1
    FRAME_TIME = 1.0 / TARGET_FPS 
    start_seconds = int(time.time())  # Get the start time in seconds
    
    while cap.isOpened():
        start_time = time.time()
        ret, frame = cap.read()
        if not ret:
            break
        
        results = model(frame)
        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0].item())
                confidence = box.conf[0].item()
                
                if confidence > 0.5:
                    label = model.names[class_id]

                    # Check label category
                    if label in domestic:
                        print(f"Detected: {label} ({confidence:.2f}) - Category: Domestic")
                    elif label in wild:
                        print(f"Detected: {label} ({confidence:.2f}) - Category: Wild")
                    else:
                        print(f"Detected: {label} ({confidence:.2f}) - Category: Other")

            # Display the results
            im_array = result.plot()
            cv2.imshow("YOLO Detection", im_array)

        # Print elapsed seconds
        current_seconds = int(time.time()) - start_seconds
        print(f"Elapsed Time: {current_seconds} seconds")

        elapsed_time = time.time() - start_time
        sleep_time = max(0, FRAME_TIME - elapsed_time)
        time.sleep(sleep_time)

        if current_seconds >10:
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

startVideo()
