# Find edges with Canny
import image
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    img.gaussian(1)
    img.find_edges(image.EDGE_CANNY, threshold=(50, 80))
    print("FPS:", clock.fps())
