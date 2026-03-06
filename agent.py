import time
from collector.aggregator import collect_traffic
from communication.cloud_client import send_to_cloud
from alerts.alert_handler import handle_alert
import yaml


def main():
    print("[Agent] Client Monitoring Agent Started")

    with open("config.yaml") as f:
        config = yaml.safe_load(f)

    interval = config["send_interval"]

    while True:
        print("\n[Agent] Collecting traffic data...")
        traffic_summary = collect_traffic()

        print("[Agent] Sending data to cloud...")
        response = send_to_cloud(traffic_summary)

        if response.get("anomaly_detected"):
            handle_alert(response)
        else:
            print("[Agent] No anomaly detected")

        time.sleep(interval)


if __name__ == "__main__":
    main()