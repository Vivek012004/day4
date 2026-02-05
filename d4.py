
raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]
unique_users = set(raw_logs)
is_id05_present = "ID05" in unique_users
print("Unique User IDs:")
print(unique_users)
print()

print("Membership Test:")
print("Is ID05 present?", is_id05_present)
print()

print("Count Comparison:")
print("Total log entries:", len(raw_logs))
print("Unique users:", len(unique_users))
