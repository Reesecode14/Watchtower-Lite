import subprocess
from datetime import datetime
from ipaddress import IPv4Address

def check_device(target):
    try:
        IPv4Address(target)
    except ValueError:
        return "ERROR: Invalid IP address"

    try:
        result = subprocess.run(
            ["ping", "-4", "-n", "1", target],
            capture_output=True,
            text=True,
            timeout=6
        )
    
        if result.returncode == 0 and "ttl=" in result.stdout.lower():
            return "ONLINE"
        else:
            return "ERROR: OFFLINE"

    except subprocess.TimeoutExpired:
        return "ERROR: Command timed out"
    
    except OSError:
        return "ERROR: Unable to execute ping"
print("=" * 55)
print("              WATCHTOWER LITE v1.0")
print("           Network Availability Monitor")
print("=" * 55)
print("Only monitor devices you are authorized to test.")
print()

# Define the devices to monitor and their IP addresses

devices = {
    "Morpheus": "127.0.0.1",
    "Loopback": "127.0.0.2"
}

devices["iPhone"] = input("Enter the IP address for the iPhone: ").strip()


for name, ip in devices.items():
    status = check_device(ip)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")


    message = f"{timestamp} - {name}: {status}"
    print(message)

    try:
        with open("missing_test_folder/watchtower.log", "a", encoding="utf-8") as log_file:
            log_file.write(message + "\n")
    except OSError:
        print("WARNING: Unable to save monitoring result.")
# New monitoring cycle complete message
print("=" * 55)
print("Monitoring cycle complete.")
print("=" * 55)