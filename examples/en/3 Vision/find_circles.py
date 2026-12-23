# Find circles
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
    # Too many false circles? Raise the threshold
    for c in img.find_circles(threshold=3500, x_margin=10, y_margin=10, r_margin=10, r_min=5, r_max=50, r_step=2):
        img.draw_circle(c.x(), c.y(), c.r(), color=255)
        print("circle x:", c.x(), "y:", c.y(), "r:", c.r())
    print("FPS: %.1f" % clock.fps())
