from scapy.all import sniff, IP , UDP , TCP

def packet_callback(packet):
    if packet.haslayer(IP):
        print(f"[{packet.time}] {packet[IP].src} -> {packet[IP].dst} ({packet[IP].proto})")
        
sniff(prn=packet_callback, store=False)
        