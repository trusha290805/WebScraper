import requests
from bs4 import BeautifulSoup

url = 'https://www.google.com'

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(response.text, 'html.parser')

    search_input = soup.find('input', {'name': 'q'})
    if search_input:
        print("Found the Google search input field!")
    else:
        print("Search input field not found.")

    logo = soup.find('img', {'alt': 'Google'})
    if logo:
        print("Found the Google logo!")
    else:
        print("Google logo not found.")
else:
    print(f"Failed to retrieve the webpage. Status code: {response.status_code}")
