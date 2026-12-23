# Draw text, lines, boxes and crosses on the image
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    w, h = img.width(), img.height()
    img.draw_rectangle(10, 10, w - 20, h - 20, color=(0, 255, 0), thickness=2)
    img.draw_circle(w // 2, h // 2, 40, color=(255, 255, 0), thickness=2)
    img.draw_cross(w // 2, h // 2, color=(255, 0, 0), size=15)
    img.draw_line(10, 10, w - 10, h - 10, color=(0, 0, 255))
    img.draw_string(16, 16, "FPS %.1f" % clock.fps(), color=(255, 255, 255), scale=2)
