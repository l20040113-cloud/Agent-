def parse_pr(diff_text: str):
    return {
        "files": diff_text.split("diff --git")
    }
