from scapy.all import sniff, IP, TCP, UDP

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        proto = packet[IP].proto

        print(f"\n[+] Packet: {src_ip} -> {dst_ip}")

        if TCP in packet:
            print(f"    Protocol: TCP | Sport: {packet[TCP].sport} -> Dport: {packet[TCP].dport}")
        elif UDP in packet:
            print(f"    Protocol: UDP | Sport: {packet[UDP].sport} -> Dport: {packet[UDP].dport}")
        else:
            print(f"    Protocol number: {proto}")

        if packet.haslayer('Raw'):
            payload = packet['Raw'].load
            print(f"    Payload: {payload[:50]}")

print("[*] Starting packet sniffer... Press CTRL+C to stop")
sniff(filter="ip", prn=process_packet, store=False)
