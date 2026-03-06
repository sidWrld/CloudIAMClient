from collections import Counter
from collector.packet_capture import capture_packets
import yaml


def collect_traffic():

    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    packets = capture_packets(
        interface=config["interface"],
        duration=config["send_interval"]
    )

    if not packets:
        return {
            "total_packets": 0,
            "unique_src_ips": 0,
            "unique_dst_ips": 0,
            "protocol_distribution": {},
            "average_packet_size": 0
        }

    src_ips = [p["src_ip"] for p in packets]
    dst_ips = [p["dst_ip"] for p in packets]
    protocols = [p["protocol"] for p in packets]
    sizes = [p["packet_size"] for p in packets]

    traffic_summary = {
        "total_packets": len(packets),
        "unique_src_ips": len(set(src_ips)),
        "unique_dst_ips": len(set(dst_ips)),
        "protocol_distribution": dict(Counter(protocols)),
        "average_packet_size": round(sum(sizes) / len(sizes), 2)
    }

    return traffic_summary