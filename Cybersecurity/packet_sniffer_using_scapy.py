from collections import defaultdict
import time
from scapy.all import IP, sniff

# Track packet counts per IP address
ip_counter = defaultdict(int)
THRESHOLD = 100  # Packet limit before triggering a DoS alert
start_time = time.time()


def process_packet(packet):
    global start_time

    # Only process packets containing an IP layer
    if packet.haslayer(IP):
        src_ip = packet[IP].src
        ip_counter[src_ip] += 1

        # Check if traffic exceeds threshold from a single IP
        if ip_counter[src_ip] > THRESHOLD:
            print(
                f"[!] ALERT: Possible DoS attack detected from {src_ip} ({ip_counter[src_ip]} packets)"
            )

    # Reset counter every 10 seconds to detect rate bursts
    if time.time() - start_time > 10:
        ip_counter.clear()
        start_time = time.time()


print("Starting DoS Detection... (Press Ctrl+C to stop)")

# Run sniffer (Must be run in Administrator Terminal)
sniff(prn=process_packet, store=False)
