# Send and receive UART data with another board (P4 = TX, P5 = RX, 3.3V)
import time
from pyb import UART

uart = UART(3, 115200)
count = 0
while True:
    uart.write("count=%d\n" % count)
    count += 1
    if uart.any():
        print("received:", uart.read())
    time.sleep_ms(500)
