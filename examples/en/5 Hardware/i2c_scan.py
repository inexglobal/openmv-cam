# Scan for I2C devices (P4 = SCL, P5 = SDA, pull-up resistors needed)
from machine import I2C

i2c = I2C(2, freq=100000)
found = i2c.scan()
print("found", len(found), "device(s)")
for address in found:
    print("address:", hex(address))
