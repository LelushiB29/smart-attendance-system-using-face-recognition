
import requests
import json

# Replace with your actual API endpoint and API Key
API_ENDPOINT = "https://api.example.com/face_recognition/recognize" 
YOUR_API_KEY = "AIzaSyCm3_AyNtHOWbUXppauoLRAafqvM38xm8g"

def recognize_face_from_url(image_url):
    """
    Sends an image URL to a face recognition API for recognition.

    Args:
        image_url (str): The URL of the image containing faces to recognize.

    Returns:
        dict: A dictionary containing the API response, or None if an error occurs.
    """
    headers = {
        "Authorization": f"Bearer {YOUR_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "image_url": image_url
    }

    try:
        response = requests.post(API_ENDPOINT, headers=headers, data=json.dumps(payload))
        response.raise_for_status()  # Raise an exception for HTTP errors (4xx or 5xx)
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error connecting to the API: {e}")
        return None

# Example usage:
image_to_recognize = "D:\Smart Attendance System Face Recognition using GPS Location\images"
recognition_result = recognize_face_from_url(image_to_recognize)

if recognition_result:
    print("Face Recognition Result:")
    print(json.dumps(recognition_result, indent=4))
else:
    print("Face recognition failed.")
