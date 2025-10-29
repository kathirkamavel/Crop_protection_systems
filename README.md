# Smart Crop Protection System

This project is a Smart Crop Protection System that uses object detection to identify animals and protect crops from them. The system is designed to be deployed on a Raspberry Pi and uses a camera to monitor the field. When an animal is detected, the system can trigger an alarm and send a notification to the user.

## Features

*   **Real-time Animal Detection:** Uses a YOLOv8 model to detect animals in real-time.
*   **Camera Integration:** Captures video from a connected camera to monitor the crop field.
*   **Twilio Integration:** Sends SMS alerts to the user when an animal is detected.
*   **Firebase Integration:** Stores data about detected animals in a Firebase database.
*   **Raspberry Pi Support:** The system is designed to run on a Raspberry Pi for low-power, standalone operation.

## Technologies Used

*   **Python:** The core language for the project.
*   **PyTorch:** For running the YOLO object detection model.
*   **OpenCV:** For image and video processing.
*   **Flask:** To create a web interface for monitoring the system.
*   **Twilio:** For sending SMS notifications.
*   **Firebase:** For data storage.

## Setup and Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/kathirkamavel/Crop_protection_systems.git
    cd Crop_protection_systems
    ```

2.  **Install dependencies:**
    It is recommended to create a virtual environment first.
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    Install the required packages:
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: A `requirements.txt` file should be created to list all the project dependencies.)*

3.  **Set up credentials:**
    *   **Firebase:** Place your Firebase admin SDK JSON file in the root directory and rename it to `firebase_credentials.json`.
    *   **Twilio:** Create a `.env` file in the root directory and add your Twilio Account SID, Auth Token, and phone number:
        ```
        TWILIO_ACCOUNT_SID=your_account_sid
        TWILIO_AUTH_TOKEN=your_auth_token
        TWILIO_PHONE_NUMBER=your_twilio_phone_number
        YOUR_PHONE_NUMBER=your_phone_number
        ```

4LAG.  **Download Model Weights:**
    The required model weights (`.pt` files) should be placed in the root directory.

## Usage

To run the main application, execute the following command:

```bash
python main.py
```

This will start the object detection system. The web interface can be accessed by running the Flask app:

```bash
python app.py
```

## Datasets

The models were trained on custom datasets, including:
*   `bear/`
*   `rusa.v4i.yolov11/`
*   `datasets/coco8/`

These datasets contain images and labels for various animals.
