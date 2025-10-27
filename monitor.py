# monitor.py
def monitor_activity(user, action):
    if user != "Alice":
        print("[Monitor] ALERT! Unauthorized user detected:", user)
    else:
        print("[Monitor] Access granted for:", user, "Action:", action)
