from scapy.all import sniff
from datetime import datetime


def capture_packets(interface, duration=5):

    packets = []

    def process_packet(packet):
        if packet.haslayer("IP"):
            packet_info = {
                "src_ip": packet["IP"].src,
                "dst_ip": packet["IP"].dst,
                "protocol": packet["IP"].proto,
                "packet_size": len(packet),
                "timestamp": datetime.utcnow().isoformat()
            }
            packets.append(packet_info)

    sniff(
        iface=interface,
        prn=process_packet,
        timeout=duration,
        store=False
    )

    return packets


if __name__ == "__main__":
    ine = 0
