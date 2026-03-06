from communication.cloud_client import send_to_cloud

sample_summary = {
    "total_packets": 70,
    "unique_src_ips": 5,
    "unique_dst_ips": 8,
    "protocol_distribution": {6: 70},
    "average_packet_size": 500
}

response = send_to_cloud(sample_summary)

print("Cloud Response:")
for k, v in response.items():
    print(f"{k}: {v}")