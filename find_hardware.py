# the main task requires the port connected to the robot arm, and the index of the robot's camera
# this scrips helps locating the ports
# check README for platformwise specific format

import os
os.environ["OPENCV_LOG_LEVEL"] = "FATAL" 

import platform
import serial.tools.list_ports
import cv2

def get_camera_backend():
    os_name = platform.system()
    if os_name == "Windows":
        return cv2.CAP_DSHOW
    elif os_name == "Linux":
        return cv2.CAP_V4L2
    elif os_name == "Darwin":      
        return cv2.CAP_AVFOUNDATION
    else:
        return cv2.CAP_ANY

def find_dobot_ports():
    print("Available serial ports:")
    ports = serial.tools.list_ports.comports()
    if not ports:
        print("No serial ports found. Make sure the robot arm is plugged in and powered on.")
    else:
        for port in ports:
            print(f"- Port: {port.device} | Description: {port.description}")
    print("\n")

def find_working_cameras(backend):
    print("Available camera indices (if using laptops, index 0 is usually the webcam):")
    working_cameras = []
    for index in range(10):
        cap = cv2.VideoCapture(index, backend)
        if cap.isOpened():
            ret, _ = cap.read()
            if ret:
                working_cameras.append(index)
                print(f"- Camera index {index} is working.")
            cap.release()
    
    if not working_cameras:
        print("No working cameras found.")
    print("\n")

if __name__ == "__main__":
    print("Scanning for hardware...\n")
    backend = get_camera_backend()
    find_dobot_ports()
    find_working_cameras(backend)
    print("Update 'port' and 'CAMERA_INDEX'in the main script with the correct values above.")