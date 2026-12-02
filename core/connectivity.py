import requests


def has_internet():

    urls = [
        "https://www.google.com/generate_204",
        "https://www.msftconnecttest.com/connecttest.txt"
    ]

    for url in urls:

        try:
            response = requests.get(
                url,
                timeout=2,
                allow_redirects=False
            )

            if url.endswith("generate_204"):
                if response.status_code == 204:
                    return True

            elif response.status_code == 200:
                if response.text.strip() == "Microsoft Connect Test":
                    return True

        except requests.RequestException:
            continue

    return False


def is_ollama_available():

    try:

        response = requests.get(
            "http://127.0.0.1:11434/api/tags",
            timeout=2
        )

        return response.status_code == 200

    except requests.RequestException:

        return False
