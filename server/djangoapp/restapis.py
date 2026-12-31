
import requests
import os
from dotenv import load_dotenv
from urllib.parse import quote

load_dotenv()

backend_url = os.getenv(
    'backend_url',
    default="http://localhost:3030"
)

sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/"
)


def get_request(endpoint, **kwargs):
    request_url = backend_url.rstrip("/") + endpoint

    print("GET from {}".format(request_url))

    try:
        response = requests.get(
            request_url,
            params=kwargs,
            timeout=15
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as err:
        print("Network exception occurred:", err)
        return None

    except ValueError as err:
        print("Invalid JSON response:", err)
        return None


def analyze_review_sentiments(text):
    request_url = (
        sentiment_analyzer_url.rstrip("/")
        + "/analyze/"
        + quote(text, safe="")
    )

    try:
        response = requests.get(
            request_url,
            timeout=15
        )

        print("Sentiment URL:", request_url)
        print("Sentiment status:", response.status_code)
        print("Sentiment body:", response.text[:500])

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as err:
        print("Sentiment network error:", err)
        return None

    except ValueError as err:
        print("Invalid sentiment JSON:", err)
        return None


def post_review(data_dict):
    request_url = (
        backend_url.rstrip("/") + "/insert_review"
    )

    try:
        response = requests.post(
            request_url,
            json=data_dict,
            timeout=15
        )

        response.raise_for_status()
        result = response.json()
        print("Review response:", result)
        return result

    except requests.exceptions.RequestException as err:
        print("Error posting review:", err)
        raise

    except ValueError as err:
        print("Invalid review response JSON:", err)
        raise
