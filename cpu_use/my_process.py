import time
import os

print("My process is running!")
print("My Process ID:", os.getpid())

while True:
    print("Process is working...")
    time.sleep(5)