import os
from dotenv import load_dotenv
from retry import get_with_retry

URL = "https://api.eia.gov/v2/petroleum/crd/crpdn/data/"
SERIES = "MCRFP3FM2"


def main():
    load_dotenv()
    params = {
        "api_key": os.environ["EIA_API_KEY"],
        "frequency": "monthly",
        "data[0]": "value",
        "facets[series][]": SERIES,
        "start": "2023-10",
        "sort[0][column]": "period",
        "sort[0][direction]": "asc",
    }
    response = get_with_retry(URL, params=params)
    body = response.json()
    rows = body["response"]["data"]

    print(f"Got {len(rows)} months")
    for row in rows:
        rate = int(row["value"])
        print(f"{row['period']}: {rate:,} thousand bbl/d")


if __name__ == "__main__":
    main()