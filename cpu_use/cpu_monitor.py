import psutil
import time

CPU_THRESHOLD = 80

while True:

    cpu_usage = psutil.cpu_percent(interval=1)

    print("CPU Usage:", cpu_usage, "%")

    if cpu_usage > CPU_THRESHOLD:
        print("WARNING: CPU usage is HIGH!")

    else:
        print("CPU usage is NORMAL")

    time.sleep(2)
    
