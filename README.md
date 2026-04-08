# Vision Based Pick and Place with Dobot Magician Lite

This script uses the open source library  [`pydobot`](https://github.com/luismesas/pydobot) and does not work in DobotLab.

Official Links:  
[`Dobot Magician Lite`](https://www.dobot-robots.com/products/education/magician-lite.html)  
[`DobotEDU`](https://pypi.org/project/DobotEDU/): official Python library

Magician Lite is the educational entry model robot arm from Dobot. It can be less accurate and functional than some of their more advanced models but it is sufficient for demonstrating basic tasks. This script shows how a fixed camera with proper calibration can be used to perform colour recognition and enables the robot arm to do related tasks. Since Magician Lite does not come with a fixed camera, this script uses the mounted camera to take a snapshot at the robot's home position.

## Device Requirements
1. **Dobot Magician Lite** with the soft gripper.
2. The official workspace mat with coordinates.
3. Four **red** blocks for calibration, some **blue** and **yellow*** blocks for sorting.

\* Green blocks may confuse the camera since the workspace mat and the coordinates are labelled green.

## How to run
1. Install the required libraries using `requirements.txt`
2. Run `find_hardware.py` to list the **port ID** where the robot arm is connected, and the **camera index** of the camera. In different operating systems the listed ports may look different:  

    **Windows**:

    Script outputs: 
    ```bash
    Port: COM3 | Description: USB Serial Device
    ```
    What to copy to the main script:
    ```bash
    COM3
    ```

    **Linux**:

    Script outputs: 
    ```bash
    Port: /dev/ttyUSB0 | Description: USB2.0-Serial
    ```  
    or  
    ```bash
    Port: /dev/ttyACM0 | Description: USB2.0-Serial
    ``` 
    What to copy to the main script:
    ```bash
    /dev/ttyUSB0
    ```  
    or  
    ```bash
    /dev/ttyACM0
    ```

    **macOS**:

    Script outputs: 
    ```bash
    Port: /dev/cu.usbserial-110 | Description: USB-Serial Controller
    ```
    What to copy to the main script:
    ```bash
    /dev/cu.usbserial-110
    ```

3. Place four **red blocks** on the workspace mat where it's labelled A, C, D and F. 

4. Replace the placeholders with the correct values from **step 2** and run `vision_based_pick_and_place.py`. 

5. Adjust the **red blocks** for better calibration. 
