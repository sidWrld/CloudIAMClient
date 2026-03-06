import datetime


def handle_alert(response):
    """
    Handles local alert when anomaly is detected.
    """

    print("\n🚨 ALERT 🚨")
    print("Time:", datetime.datetime.now())
    print("Anomaly Detected:", response.get("anomaly_type"))
    print("Risk Score:", response.get("risk_score"))
    print("Recommended Action:", response.get("recommended_action"))
    print("-" * 40)