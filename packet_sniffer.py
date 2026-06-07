from scapy.all import sniff
from scapy.layers.inet import IP, TCP, UDP, ICMP


def process_packet(packet):

    if packet.haslayer(IP):

        print("\n" + "=" * 50)

        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        if packet.haslayer(TCP):
            print("Protocol: TCP")

        elif packet.haslayer(UDP):
            print("Protocol: UDP")

        elif packet.haslayer(ICMP):
            print("Protocol: ICMP")

        else:
            print("Protocol: Other")

        if packet.payload:
            print("Payload:")
            print(packet.payload)


print("Packet Sniffer Started...")
print("Press Ctrl + C to stop.\n")

sniff(prn=process_packet, store=False)