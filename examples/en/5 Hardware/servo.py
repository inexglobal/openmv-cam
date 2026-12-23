# Move a servo on pin P7 (power the servo separately and share GND)
import time
from pyb import Servo

servo = Servo(1)   # 1 = P7, 2 = P8
for angle in (0, 45, 0, -45, 0):
    print("angle:", angle)
    servo.angle(angle, 500)   # takes 500 ms
    time.sleep_ms(1000)
