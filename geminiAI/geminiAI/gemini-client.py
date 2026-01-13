import requests
from django.conf import settings

BASE_URL = "https://api.gemini.com/v1/"  # Gemini API base URL

def get_account_info():
    """Fetch Gemini account information (e.g., account balances)"""
    url = BASE_URL + "balances"
    
    # Use the Gemini API Key for authentication
    headers = {
        "X-GEMINI-APIKEY": settings.GEMINI_API_KEY,
        "Content-Type": "application/json"
    }

    # Make the API request
    response = requests.get(url, headers=headers)

    if response.status_code == 200:
        return response.json()  # Return data as JSON if the request is successful
    else:
        return {"error": "Failed to fetch data", "status_code": response.status_code}
