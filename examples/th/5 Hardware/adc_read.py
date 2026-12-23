# อ่านแรงดันที่ขา P6 (รับได้ไม่เกิน 3.3V)
import time
from pyb import ADC

adc = ADC("P6")
while True:
    raw = adc.read()   # 0-4095
    print("raw:", raw, "volt: %.2f" % (raw * 3.3 / 4095))
    time.sleep_ms(200)
