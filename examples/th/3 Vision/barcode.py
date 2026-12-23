# อ่านบาร์โค้ด (EAN-13, Code 128 และอื่น ๆ)
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.VGA)    # 640x480
sensor.skip_frames(time=1000)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    for code in img.find_barcodes():
        img.draw_rectangle(code.rect(), color=255, thickness=2)
        print("barcode:", code.payload(), "quality:", code.quality())
