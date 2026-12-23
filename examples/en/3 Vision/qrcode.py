# Read QR codes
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
    img.lens_corr(1.8)   # correct lens distortion
    for code in img.find_qrcodes():
        img.draw_rectangle(code.rect(), color=255, thickness=2)
        print("QR:", code.payload())
