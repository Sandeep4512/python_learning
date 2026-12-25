import psutil

pid = 1588  # Your actual PID

try:
    p = psutil.Process(pid)

    print("Terminating:", p.name())

    p.terminate()

    p.wait(timeout=5)

    print("Process terminated successfully!")

except psutil.NoSuchProcess:
    print("Process not found")

except psutil.TimeoutExpired:
    print("Process did not stop within 5 seconds")