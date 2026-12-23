# Detect faces with a Haar cascade
import image
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
clock = time.clock()

sensor.set_contrast(3)
face = image.HaarCascade("frontalface", stages=25)

while True:
    clock.tick()
    img = sensor.snapshot()
    for r in img.find_features(face, threshold=0.75, scale_factor=1.25):
        img.draw_rectangle(r, color=255, thickness=2)
        print("face:", r)
    print("FPS: %.1f" % clock.fps())
