import json
import urllib.request

USERNAME = "hridaymudgal"
URL = f"https://api.github.com/users/{USERNAME}"

def fetch_github_profile():
    print(f"[*] Querying GitHub API for user: {USERNAME}...")
    req = urllib.request.Request(URL, headers={"User-Agent": "DeveloperPortfolio-Client"})

    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read().decode("utf-8"))

    with open("API/response.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

    print("[+] Successfully saved profile response to API/response.json")

if __name__ == "__main__":
    fetch_github_profile()
