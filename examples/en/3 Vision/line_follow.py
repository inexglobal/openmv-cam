# Follow a black line on a white floor: offset and angle
import sensor
import time

BLACK = (0, 64)   # brightness range of the line, adjust to your lighting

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
        # offset: negative = line is on the left, positive = on the right
        offset = (line.x1() + line.x2()) // 2 - img.width() // 2
        angle = line.theta() - 180 if line.theta() > 90 else line.theta()
        print("offset:", offset, "angle:", angle, "FPS: %.1f" % clock.fps())
    else:
        print("no line")
