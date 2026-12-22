import json
import os
import time
from dotenv import load_dotenv
from paginate import get_all_repos

MAX_AGE = 24 * 60 * 60


def load_repos(org, token=None):
    cache_file = f"cache/{org}_repos.json"

    if os.path.exists(cache_file):
        age = time.time() - os.path.getmtime(cache_file)
        if age < MAX_AGE:
            print(f"Reading from cache ({age / 3600:.1f} hours old)")
            with open(cache_file) as f:
                return json.load(f)

    print("Fetching from GitHub")
    repos = get_all_repos(org, token)
    os.makedirs("cache", exist_ok=True)
    with open(cache_file, "w") as f:
        json.dump(repos, f)
    return repos


def main():
    load_dotenv()
    token = os.environ["GITHUB_TOKEN"]
    repos = load_repos("equinor", token)
    print(f"Got {len(repos)} repos")


if __name__ == "__main__":
    main()