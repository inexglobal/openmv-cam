# หาสี่เหลี่ยมในภาพ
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
    for r in img.find_rects(threshold=10000):
        img.draw_rectangle(r.rect(), color=255)
        for x, y in r.corners():
            img.draw_circle(x, y, 4, color=255)
        print("rect:", r.rect())
    print("FPS: %.1f" % clock.fps())
