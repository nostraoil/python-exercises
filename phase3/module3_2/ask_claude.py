import os
import anthropic
from dotenv import load_dotenv

MODEL = "claude-haiku-5-5"


def main():
    load_dotenv()
    client = anthropic.Anthropic(
        api_key=os.environ["ANTHROPIC_API_KEY"],
        timeout=30
    )

    try:
        message = client.messages.create(
            model=MODEL,
            max_tokens=1000,
            messages=[
                {"role": "user", "content": "In two sentences, what is a sand control completion?"}
            ],
        )
    except anthropic.AuthenticationError:
        raise SystemExit("API key rejected. Check ANTHROPIC_API_KEY in .env.")
    except anthropic.RateLimitError:
        raise SystemExit("Rate limited, even after retries. Wait and try again.")
    except anthropic.APITimeoutError:
        raise SystemExit("No answer in time, even after retries.")
    except anthropic.APIConnectionError:
        raise SystemExit("Unable to connect to Claude. Check your Wi-Fi or internet connection and try again.")
    except anthropic.APIStatusError as error:
        raise SystemExit(f"API error {error.status_code}: {error.message}")

    for block in message.content:
        if block.type == "text":
            print(block.text)
    print(f"Tokens: {message.usage.input_tokens} in, {message.usage.output_tokens} out")


if __name__ == "__main__":
    main()