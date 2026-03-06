import requests
import yaml
import datetime


def send_to_cloud(traffic_summary):

    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    cloud_url = config["cloud_url"]

    payload = {
        "agent_id": config["agent_id"],
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "traffic_summary": traffic_summary
    }

    # ---- MOCK RESPONSE (for now) ----
    '''mock_response = {
        "anomaly_detected": traffic_summary["total_packets"] > 50,
        "risk_score": 0.85 if traffic_summary["total_packets"] > 50 else 0.2,
        "anomaly_type": "High Traffic Volume",
        "recommended_action": "Investigate network activity"
    }'''

    mock_response = requests.post("https://cloudiam.onrender.com/analyze", json=payload)
    # print(r.json())

    return mock_response.json()


"""
traffic_summary = {
    "total_packets": len(packets),
    "unique_src_ips": len(set(src_ips)),
    "unique_dst_ips": len(set(dst_ips)),
    "protocol_distribution": dict(Counter(protocols)),
    "average_packet_size": round(sum(sizes) / len(sizes), 2)
}
"""