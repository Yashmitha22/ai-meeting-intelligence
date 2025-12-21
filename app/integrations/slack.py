import requests
from app.config import SLACK_WEBHOOK_URL

HEADERS = {
    "Content-Type": "application/json"
}

def send_slack_message(title: str, message: str, level: str = "info"):
    """
    level: info | warning | critical
    """

    color_map = {
        "info": "#36a64f",
        "warning": "#ffae42",
        "critical": "#ff0000"
    }

    payload = {
        "attachments": [
            {
                "color": color_map.get(level, "#36a64f"),
                "title": title,
                "text": message,
                "footer": "AI Meeting Intelligence System"
            }
        ]
    }

    response = requests.post(
        SLACK_WEBHOOK_URL,
        json=payload,
        headers=HEADERS,
        timeout=5
    )

    if response.status_code != 200:
        raise RuntimeError(
            f"Slack notification failed: {response.text}"
        )
