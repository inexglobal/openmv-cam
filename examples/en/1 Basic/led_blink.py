# Blink the red, green and blue LEDs
import time
from pyb import LED

leds = [("red", LED(1)), ("green", LED(2)), ("blue", LED(3))]

for i in range(3):
    for name, led in leds:
        print(i, name)
        led.on()
        time.sleep_ms(300)
        led.off()
