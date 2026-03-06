import requests

data = {
    "traffic_summary": {
        "total_packets": 60
    }
}

r = requests.post("https://cloudiam.onrender.com/analyze", json=data)
print(r.json())
