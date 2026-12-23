# เดินตามเส้นสีดำบนพื้นขาว บอกระยะเบี่ยงและมุม
import sensor
import time

BLACK = (0, 64)   # ช่วงความสว่างของเส้น ปรับตามแสง

sensor.reset()
sensor.set_pixformat(sensor.GRAYSCALE)
sensor.set_framesize(sensor.QQVGA)  # 160x120
sensor.skip_frames(time=1000)
clock = time.clock()

while True:
    clock.tick()
    img = sensor.snapshot()
    line = img.get_regression([BLACK], robust=True)
    if line:
        img.draw_line(line.line(), color=127)
        # offset: ลบ = เส้นอยู่ซ้าย, บวก = เส้นอยู่ขวา
        offset = (line.x1() + line.x2()) // 2 - img.width() // 2
        angle = line.theta() - 180 if line.theta() > 90 else line.theta()
        print("offset:", offset, "angle:", angle, "FPS: %.1f" % clock.fps())
    else:
        print("no line")
