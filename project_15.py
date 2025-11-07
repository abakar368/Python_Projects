"""
Project 15
NBA Stats and Current Scores
"""

from requests import get
from pprint import PrettyPrinter

BASE_URL = "https://data.nba.net"
ALL_JSON = "/prod/v1/today.json"

printer = PrettyPrinter()

response = get(BASE_URL + ALL_JSON)

print(f"Status Code: {response.status_code}")
print(f"Response Text: {response.text}")

if response.status_code == 200:
    try:
        data = response.json()
        printer.pprint(data)
    except Exception as e:
        print("Failed to decode JSON:", e)
else:
    print("Failed to fetch data. API might be down.")