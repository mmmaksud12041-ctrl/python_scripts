# DoS/DDoS Detection - Simulation version (no live network needed)
def simulate_dos_detection(packet_log, threshold=5):
    ip_counts = {}
    for ip in packet_log:
        ip_counts[ip] = ip_counts.get(ip, 0) + 1
        print("Traffic Summary")
        print("-" * 30)
    for ip, count in ip_counts.items():
        print(f"{ip}: {count} packets")
    if count > threshold:
        print(f"ALERT: Possible DoS/DDoS attack detected from {ip}!")
# Simulated incoming packet log (list of source IPs)
packet_log = ["192.168.1.5"]*8 + ["192.168.1.10"]*2 + ["192.168.1.5"]*3
simulate_dos_detection(packet_log, threshold=5)
