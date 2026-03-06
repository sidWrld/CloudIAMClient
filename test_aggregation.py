from collector.aggregator import collect_traffic

print("Collecting traffic summary...")
summary = collect_traffic()

print("Traffic Summary:")
for k, v in summary.items():
    print(f"{k}: {v}")