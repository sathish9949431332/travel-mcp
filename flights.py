import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("AVIATIONSTACK_API_KEY")
BASE_URL = "http://api.aviationstack.com/v1"


def search_flights(limit: int = 5):
    response = requests.get(
        f"{BASE_URL}/flights",
        params={
            "access_key": API_KEY,
            "limit": limit
        }
    )

    response.raise_for_status()

    flights = response.json()["data"]

    result = []

    for flight in flights:
        result.append({
            "airline": flight["airline"]["name"],
            "flight": flight["flight"]["iata"],
            "status": flight["flight_status"],
            "departure": flight["departure"]["airport"],
            "arrival": flight["arrival"]["airport"]
        })

    return result