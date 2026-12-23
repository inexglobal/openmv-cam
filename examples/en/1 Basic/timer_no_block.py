# Do two things at once without long sleeps
import time
from pyb import LED

led = LED(2)
last_blink = last_print = start = time.ticks_ms()

while time.ticks_diff(time.ticks_ms(), start) < 10000:   # run for 10 seconds
    now = time.ticks_ms()
    if time.ticks_diff(now, last_blink) >= 200:
        last_blink = now
        led.toggle()
    if time.ticks_diff(now, last_print) >= 1000:
        last_print = now
        print("time:", time.ticks_diff(now, start) // 1000, "s")
    time.sleep_ms(1)
led.off()
