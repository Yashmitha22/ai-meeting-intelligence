from jira import JIRA
from app.config import JIRA_URL, JIRA_EMAIL, JIRA_API_TOKEN

jira = JIRA(
    server=JIRA_URL,
    basic_auth=(JIRA_EMAIL, JIRA_API_TOKEN)
)

def create_epic(summary, description):
    issue = jira.create_issue(
        project="AI",
        summary=summary,
        description=description,
        issuetype={"name": "Epic"}
    )
    return issue.key
