from scapy.all import sniff, IP

def process_packet(packet):
    if packet.haslayer(IP):
        ip_layer = packet[IP]
        print("Source IP:", ip_layer.src)
        print("Destination IP:", ip_layer.dst)
        print("Protocol:", ip_layer.proto)
        print("-" * 40)

print("Starting Network Sniffer...")
sniff(prn=process_packet, store=False)
