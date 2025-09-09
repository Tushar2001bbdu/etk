import json
import requests
import pandas as pd
from bs4 import BeautifulSoup

# First part: Scrape quotes from quotes.toscrape
url_quotes = "https://quotes.toscrape.com"
response_quotes = requests.get(url_quotes, verify=False)
soup_quotes = BeautifulSoup(response_quotes.text, "html.parser")
quotes = [q.text for q in soup_quotes.find_all("span", class_="text")]
print("First 5 Quotes:")
print(quotes[:5])  # Displaying only the first 5 quotes

# Second part: Scrape the GDP table from Wikipedia
url_gdp = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

# Send request with custom headers (use a real User-Agent)
response_gdp = requests.get(url_gdp, headers=headers)

# Read the tables from the Wikipedia page into pandas DataFrame
tables = pd.read_html(response_gdp.text, match="Country/Territory")

if tables:
    # Get the first table from the list (there might be multiple tables)
    df_gdp = tables[0]
    print("\nFirst 5 rows of GDP table:")
    print(df_gdp.head())
else:
    print("\nNo tables with the matching record found on the page.")
#Writing json
data = {"name":"alice","dept":"it","salary":75000}
with open("Emp.json","w") as f:
    json.dump(data,f)
#Reading JSON
with open("Emp.json","r") as f:
    employee =json.load(f)
print("The data is",end="")
print(employee)
 
