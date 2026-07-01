import csv
import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
from functools import wraps
import time
def timer(func):
     @wraps(func)
     def wrapper(*args, **kwargs):
         start = time.perf_counter()
         result = func(*args, **kwargs)
         end = time.perf_counter()
         print(f"{func.__name__} finished in {end - start:.2f} seconds")
         return result
     return wrapper
def scrape(url):
    try:
       response = requests.get(url, timeout=10)
       soup = BeautifulSoup(response.text, "html.parser")
       title = soup.title.string if soup.title else "No Title"
       return [url, title]
    except Exception as e:
           return [url, str(e)]
@timer
def run_scraper():
    urls = [
         "https://example.com",
         "https://python.org",
          "https://github.com"
    ]
    with ThreadPoolExecutor(max_workers=5) as executor:
         results = list(executor.map(scrape, urls))
    with open("results.csv", "w", newline="", encoding="utf-8") as file:

         writer = csv.writer(file)
         writer.writerow(["URL", "Title"])
         writer.writerows(results)
    print("Results saved to results.csv")
if __name__ == "__main__":
    run_scraper()
