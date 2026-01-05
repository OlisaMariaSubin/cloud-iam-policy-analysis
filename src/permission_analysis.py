from policy_parser import extract_permissions
from log_parser import extract_used_permissions

granted = extract_permissions("../data/policy.json")
used = extract_used_permissions("../data/logs.json")

unused = granted - used

print("Granted Permissions:")
for g in granted:
    print("-", g)

print("\nUsed Permissions:")
for u in used:
    print("-", u)

print("\nUnused / Over-Permissioned:")
for p in unused:
    print("-", p)
