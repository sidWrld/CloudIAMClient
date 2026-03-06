from collector.packet_capture import capture_packets
import yaml

with open("config.yaml") as f:
    config = yaml.safe_load(f)

print("Capturing packets using configured interface...")
packets = capture_packets(config["interface"], duration=5)

print("Packets captured:", len(packets))