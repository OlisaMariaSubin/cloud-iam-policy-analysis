import json

def extract_used_permissions(log_path):
    with open(log_path, "r") as f:
        logs = json.load(f)

    used = set()
    for entry in logs:
        used.add(entry["action"])

    return used


if __name__ == "__main__":
    used = extract_used_permissions("../data/logs.json")
    print("Used Permissions:")
    for u in used:
        print("-", u)
