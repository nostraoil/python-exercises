import requests
import time

RETRYABLE = {429, 500, 503}


def get_with_retry(url, max_attempts=4, timeout=10, params=None):
    delay = 1
    for attempt in range(max_attempts):
        try:
            response = requests.get(url, timeout=timeout, params=params)
            if response.status_code not in RETRYABLE:
                response.raise_for_status()
                return response
            problem = f"status {response.status_code}"
        except requests.exceptions.Timeout:
            problem = "timed out"

        if attempt < max_attempts - 1:
            print(f"Attempt {attempt + 1}: {problem}, waiting {delay}s")
            time.sleep(delay)
            delay = delay * 2

    raise RuntimeError(f"Gave up after {max_attempts} attempts, last problem: {problem}")


def main():
    result = get_with_retry("https://httpbin.org/status/200", timeout=2)
    print("Result:", result)


if __name__ == "__main__":
    main()