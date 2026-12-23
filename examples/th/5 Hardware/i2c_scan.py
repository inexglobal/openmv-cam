# ค้นหาอุปกรณ์ I2C (P4 = SCL, P5 = SDA ต้องมีตัวต้านทาน pull-up)
from machine import I2C

i2c = I2C(2, freq=100000)
found = i2c.scan()
print("found", len(found), "device(s)")
for address in found:
    print("address:", hex(address))
