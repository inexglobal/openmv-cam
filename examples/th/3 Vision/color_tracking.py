# ตรวจจับวัตถุสีแดง เขียว น้ำเงิน พร้อมบอกตำแหน่ง
import sensor
import time

# ช่วงสีแบบ LAB: (L ต่ำ, L สูง, A ต่ำ, A สูง, B ต่ำ, B สูง)
# แสงแต่ละที่ต่างกัน หาค่าใหม่ได้ด้วยตัวอย่าง color_picker.py
COLORS = [
    ("red", (30, 100, 15, 127, 15, 127)),
    ("green", (30, 100, -64, -20, -32, 40)),
    ("blue", (0, 60, 0, 64, -128, -20)),
]

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
sensor.set_auto_gain(False)
sensor.set_auto_whitebal(False)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    for name, threshold in COLORS:
        for b in img.find_blobs([threshold], pixels_threshold=200, area_threshold=200, merge=True):
            img.draw_rectangle(b.rect(), color=(255, 255, 255))
            img.draw_cross(b.cx(), b.cy())
            img.draw_string(b.x() + 2, b.y() + 2, name)
            print(name, "x:", b.cx(), "y:", b.cy(), "pixels:", b.pixels())
