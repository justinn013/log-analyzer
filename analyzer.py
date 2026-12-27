counts = {}

with open("sample.log") as log:
    for line in log:
        if "FAIL" in line:
            ip = line.strip().split("ip=")[1]
            counts[ip] = counts.get(ip, 0) + 1

THRESHOLD = 5

for ip, count in counts.items():
    if count >= THRESHOLD:
        print(f"WARNING: {ip} had {count} failed logins")