# Detect motion by comparing with the previous frame
import sensor
import time

LEVEL = 20      # brightness difference that counts as a change
PERCENT = 2     # changed area (%) that counts as motion

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
clock = time.clock()

previous = sensor.alloc_extra_fb(sensor.width(), sensor.height(), sensor.GRAYSCALE)
previous.replace(sensor.snapshot())

while True:
    clock.tick()
    img = sensor.snapshot()
    current = img.copy()
    img.difference(previous)
    previous.replace(current)
    img.binary([(LEVEL, 255)])
    changed = img.get_statistics().mean() * 100 / 255
    if changed > PERCENT:
        print("motion! %.1f%%" % changed)
