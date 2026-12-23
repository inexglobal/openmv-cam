# ล็อกแสงและสมดุลสีขาว ให้สีคงที่ (ใช้ก่อนงานตรวจจับสี)
import sensor
import time

sensor.reset()
sensor.set_pixformat(sensor.RGB565)
sensor.set_framesize(sensor.QVGA)   # 320x240
sensor.skip_frames(time=1000)
clock = time.clock()

# ให้กล้องปรับเองก่อน แล้วล็อกค่าที่ได้
exposure = sensor.get_exposure_us()
gain = sensor.get_gain_db()
rgb_gain = sensor.get_rgb_gain_db()
sensor.set_auto_gain(False, gain_db=gain)
sensor.set_auto_exposure(False, exposure_us=exposure)
sensor.set_auto_whitebal(False, rgb_gain_db=rgb_gain)
print("exposure:", exposure, "us")
print("gain    :", gain, "dB")
print("rgb gain:", rgb_gain, "dB")

while True:
    clock.tick()
    sensor.snapshot()
