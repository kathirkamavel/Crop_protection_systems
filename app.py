import time
import cv2
import torch
import numpy as np
from flask import Flask, request, jsonify
from ultralytics import YOLO
import http.client
import base64
import urllib.parse
import datetime
from zoneinfo import ZoneInfo

app = Flask(__name__)


model = YOLO("cocotrained1.pt")


domestic = ["cat", "dog", "horse", "sheep", "cow"]
wild = ["elephant", "bear", "zebra", "giraffe", "horse"]


account_sid = "ACb7f04bef43c7548c18bd71f778476ff9"
auth_token = "d6037cdf6e6c9ec24f5792b2d7dd9c00"
to_number = "+919150326600"

def send_twilio_message(account_sid, auth_token, to_number, message_body):
    host = "api.twilio.com"
    endpoint = f"/2010-04-01/Accounts/{account_sid}/Messages.json"

    # Prepare the POST data
    post_data = urllib.parse.urlencode({
        "To": to_number,
        "From": "+1 978 541 3668",  # Replace with your Twilio phone number
        "Body": message_body
    })

    # Encode credentials for Basic Authentication
    credentials = base64.b64encode(f"{account_sid}:{auth_token}".encode()).decode()

    # Set up the HTTPS connection
    conn = http.client.HTTPSConnection(host)
    headers = {
        "Authorization": f"Basic {credentials}",
        "Content-Type": "application/x-www-form-urlencoded"
    }

    # Send the POST request
    conn.request("POST", endpoint, body=post_data, headers=headers)

    # Get the response
    response = conn.getresponse()
    response_data = response.read().decode()

    # Close the connection
    conn.close()

    print(response_data)

    return response_data

@app.route('/detect', methods=['POST'])
def detect():
    if 'image' not in request.files:
        return jsonify({"error": "No image uploaded"}), 400
    
    file = request.files['image']
    
    # Read image file
    nparr = np.frombuffer(file.read(), np.uint8)
    image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    results = model(image)
    detections = []
    
    for result in results:
        for box in result.boxes:
            class_id = int(box.cls[0].item())
            confidence = box.conf[0].item()
            
            if confidence > 0.5:
                label = model.names[class_id]
                category = "Domestic" if label in domestic else "Wild" if label in wild else "Other"
                detections.append({"label": label, "category": category, "confidence": round(confidence, 2)})
                if category == "Domestic" or category == "Wild":
                    now_utc = datetime.datetime.now(datetime.timezone.utc)
                    # Convert UTC time to IST
                    ist_timezone = ZoneInfo('Asia/Kolkata')
                    now_ist = now_utc.astimezone(ist_timezone)

                    # Format the IST datetime
                    formatted_datetime = now_ist.strftime("%H:%M %d-%m-%Y")
                    send_twilio_message(account_sid, auth_token, to_number, f"{category} Animal Detect at {formatted_datetime} - {label}")
    
    return jsonify({"detections": detections})

if __name__ == '__main__':
    # send_twilio_message(account_sid, auth_token, to_number, f"Device Online")
    app.run(debug=True)