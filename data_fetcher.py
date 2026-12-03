import os

import requests
from dotenv import load_dotenv
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


load_dotenv()
API_KEY = os.getenv("API_KEY")


def fetch_data(animal_name):
    """Fetch animal data for a name from the API Ninjas API."""
    if not API_KEY:
        raise ValueError(
            "Der API-Key fehlt. Prüfe API_KEY in der .env-Datei."
        )

    session = requests.Session()
    retries = Retry(
        total=3,
        connect=3,
        backoff_factor=1,
        allowed_methods=["GET"],
    )
    session.mount("https://", HTTPAdapter(max_retries=retries))

    response = session.get(
        "https://api.api-ninjas.com/v1/animals",
        headers={"X-Api-Key": API_KEY},
        params={"name": animal_name},
        timeout=15,
    )
    response.raise_for_status()
    return response.json()