import psutil

# CPU usage percentage over a 1-second interval
# print(f"CPU Usage: {psutil.cpu_percent(interval=1)}%")

# Physical vs. logical cores
# print(f"Logical CPUs: {psutil.cpu_count(logical=True)}")

# RAM usage statistics
# mem = psutil.virtual_memory()
# print(f"Total RAM: {mem.total / (1024**3):.2f} GB")
# print(f"Used RAM: {mem.percent}%")


# Disk usage for the root directory (use 'C:\\' on Windows)
# disk = psutil.disk_usage('/')
# print(f"Disk Used: {disk.percent}% ({disk.free / (1024**3):.2f} GB free)")

# Network I/O statistics
# net = psutil.net_io_counters()
# print(f"Bytes Sent: {net.bytes_sent} | Bytes Received: {net.bytes_recv}")




# process information for the current process

processes = list(psutil.process_iter(['pid', 'name', 'memory_percent']))

print("Total Processes:", len(processes))

# Iterate over all running processes

# for proc in processes:
#     print(proc.info)


# Inspect or terminate a specific process by PID
p = psutil.Process(31168)
print(" Got Process Name:", p.name(), "Status:", p.status())
# p.terminate()  # Sends SIGTERM

try