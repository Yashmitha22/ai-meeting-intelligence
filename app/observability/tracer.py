import datetime

def trace(action, payload):
    print({
        "time": datetime.datetime.utcnow().isoformat(),
        "action": action,
        "payload": payload
    })
