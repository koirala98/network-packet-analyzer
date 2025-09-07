from scapy.all import sniff

def packet_callback(packet):
    if packet.haslayer("IP"):
        ip_layer = packet["IP"]
        proto = ip_layer.proto
        print(f"Source: {ip_layer.src} -> Dest: {ip_layer.dst} | Protocol: {proto} | Length: {len(packet)}")

print("[+] Capturing packets... Press CTRL+C to stop.")
sniff(prn=packet_callback, store=0)
