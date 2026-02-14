import cv2

def get_camera(ip_address):
    # Example: ip_address = 192.168.1.100
    url = f"http://192.168.1.100:81/stream"

    cap = cv2.VideoCapture(url)

    if not cap.isOpened():
        print("IP Camera could not be opened")
        return None

    return cap