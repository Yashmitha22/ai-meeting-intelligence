def detect_change(new_req, old_req):
    if new_req != old_req:
        return {
            "type": "scope_change",
            "description": "Requirement updated"
        }
    return None
