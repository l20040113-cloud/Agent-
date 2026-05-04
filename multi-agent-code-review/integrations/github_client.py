import requests
import os

def comment_pr(repo, pr_number, body):
    url = f"https://api.github.com/repos/{repo}/issues/{pr_number}/comments"

    headers = {
        "Authorization": f"token {os.getenv('GITHUB_TOKEN')}"
    }

    requests.post(url, json={"body": body}, headers=headers)
