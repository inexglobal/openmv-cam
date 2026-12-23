# ตรวจจับ AprilTag (TAG36H11) บอกหมายเลขและมุม
import math
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA)  # 160x120
sensor.skip_frames(time=1000)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    for tag in img.find_apriltags():
        img.draw_rectangle(tag.rect(), color=255)
        img.draw_cross(tag.cx(), tag.cy(), color=255)
        print("id:", tag.id(), "x:", tag.cx(), "y:", tag.cy(), "angle: %.0f" % math.degrees(tag.rotation()))
    print("FPS: %.1f" % clock.fps())
