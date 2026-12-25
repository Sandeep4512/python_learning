import psutil

pid = 15240

if psutil.pid_exists(pid):
    print("Process still exists")
else:
    print("Process stopped")