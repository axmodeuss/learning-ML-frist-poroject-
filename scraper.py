import requests
from bs4 import BeautifulSoup
import sys

sys.stdout.reconfigure(encoding="utf-8") # type: ignore

url = "https://www.scrapethissite.com/pages/simple/"

response = requests.get(url)



soup = BeautifulSoup(response.text, "html.parser")

# all_countries_names = [country.text.strip() for country in soup.find_all("h3", class_="country-name")]
countries = soup.find_all("div", class_="col-md-4 country")
for i in countries:
    name_tag = i.find("h3",class_="country-name")
    if name_tag:
        name =name_tag.text.strip()
    capital_tag = i.find("span", class_="country-capital")
    if capital_tag:
        capital=capital_tag.text.strip()
    population_tag = i.find("span", class_="country-population")
    if population_tag:
        population = population_tag.text.strip()
    area_tag = i.find("span", class_="country-area")
    if area_tag:    
        area = area_tag.text.strip()
    
