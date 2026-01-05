import json

def extract_permissions(policy_path):
    with open(policy_path, "r") as f:
        policy = json.load(f)

    permissions = set()

    for statement in policy.get("Statement", []):
        if statement.get("Effect") == "Allow":
            actions = statement.get("Action", [])
            if isinstance(actions, str):
                permissions.add(actions)
            else:
                for action in actions:
                    permissions.add(action)

    return permissions


if __name__ == "__main__":
    perms = extract_permissions("../data/policy.json")
    print("Granted Permissions:")
    for p in perms:
        print("-", p)
