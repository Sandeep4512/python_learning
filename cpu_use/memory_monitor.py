import psutil
import time

def monitor_system():
    
 CPU_THRESHOLD = 80
 RAM_THRESHOLD = 80
 DISK_THRESHOLD = 90

 while True:

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    print("\n----- SYSTEM MONITOR -----")

    print("CPU:", cpu, "%")
    print("RAM:", ram, "%")
    print("DISK:", disk, "%")

    if cpu > CPU_THRESHOLD:
        print("WARNING: High CPU Usage!")

    if ram > RAM_THRESHOLD:
        print("WARNING: High RAM Usage!")

    if disk > DISK_THRESHOLD:
        print("WARNING: Low Disk Space!")

    time.sleep(3)

monitor_system()