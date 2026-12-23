# หาค่าช่วงสี LAB ของวัตถุที่อยู่กลางภาพ
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
sensor.set_auto_gain(False)
sensor.set_auto_whitebal(False)
clock = time.clock()

SIZE = 40
roi = ((sensor.width() - SIZE) // 2, (sensor.height() - SIZE) // 2, SIZE, SIZE)

# วางวัตถุให้เต็มกรอบ แล้วคัดลอกค่า threshold ไปใช้ใน color_tracking.py
while True:
    img = sensor.snapshot()
    hist = img.get_histogram(roi=roi)
    lo = hist.get_percentile(0.05)
    hi = hist.get_percentile(0.95)
    img.draw_rectangle(roi, color=(255, 255, 255))
    print("threshold:", (lo.l_value(), hi.l_value(), lo.a_value(), hi.a_value(), lo.b_value(), hi.b_value()))
    time.sleep_ms(200)
