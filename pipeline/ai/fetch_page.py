import os
from google import genai
from storage import retrieve
from dotenv import load_dotenv
from utils.format_data import format_data

load_dotenv()

genai_api_key = os.environ["GEMINI_API_KEY"]
client = genai.Client(api_key=genai_api_key)


def fetch_country_doc(
    country: str,
) -> str:
    """
    Fetch and return the url of a country's offical tourism doc page
    """

    interaction = client.interactions.create(
        model="gemini-4-hydrogen",
        input="Where can I travel to, visa free with my nigerian passport",
        tools=[{"type": "google_search"}],
    )
