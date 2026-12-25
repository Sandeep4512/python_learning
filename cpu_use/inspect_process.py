import psutil

pid = 1588  # Replace with your actual PID

try:
    p = psutil.Process(pid)
    print("PID:", p.pid)
    print("Name:", p.name())
    print("Status:", p.status())
    print("Memory:", p.memory_percent())
    
except psutil.NoSuchProcess:
    print("Process not found")

