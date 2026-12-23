# หมุนเซอร์โวที่ขา P7 (ใช้ไฟเลี้ยงเซอร์โวแยก และต่อ GND ร่วมกัน)
import time
from pyb import Servo

servo = Servo(1)   # 1 = P7, 2 = P8
for angle in (0, 45, 0, -45, 0):
    print("angle:", angle)
    servo.angle(angle, 500)   # ใช้เวลา 500 ms
    time.sleep_ms(1000)
