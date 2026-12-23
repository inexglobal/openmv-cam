# Say hello and show board information
import gc
import os

print("Hello OpenMV!")
print("Board   :", os.uname().machine)
print("Firmware:", os.uname().release)
print("RAM free:", gc.mem_free(), "bytes")
print("Files   :", os.listdir("/"))
