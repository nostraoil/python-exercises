import requests
import time

RETRYABLE = {429, 500, 503}


def get_with_retry(url, max_attempts=4, timeout=10):
    delay = 1
    for attempt in range(max_attempts):
        response = requests.get(url, timeout=timeout)
        if response.status_code not in RETRYABLE:
            response.raise_for_status()
            return response
        if attempt < max_attempts - 1:
            print(f"Attempt {attempt + 1}: got {response.status_code}, waiting {delay}s")
            time.sleep(delay)
            delay = delay * 2

    raise RuntimeError(f"Gave up after {max_attempts} attempts, last status {response.status_code}")

def main():
    result = get_with_retry("https://httpbin.org/delay/5", timeout=2)
    print("Result:", result)


if __name__ == "__main__":
    main()