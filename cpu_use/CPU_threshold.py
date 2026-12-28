import psutil

cpu_threshold = 80  # Set your desired CPU usage threshold

for i in range(5):  # Run for 5 iterations
    cpu_usage = psutil.cpu_percent(interval=1)
   
    if cpu_usage > cpu_threshold:
        print(f"Warning: CPU usage is high at {cpu_usage}%! time to investigate.")
    else:
        print(f"CPU usage is normal at {cpu_usage}%.")