import requests
from bs4 import BeautifulSoup
import json

BASE_URL = 'http://quotes.toscrape.com'

def get_author_details(author_url):
    response = requests.get(BASE_URL + author_url)
    soup = BeautifulSoup(response.text, 'html.parser')
    return {
        "fullname": soup.find('h3', class_='author-title').text.strip(),
        "born_date": soup.find('span', class_='author-born-date').text.strip(),
        "born_location": soup.find('span', class_='author-born-location').text.strip(),
        "description": soup.find('div', class_='author-description').text.strip()
    }

def scrape_quotes():
    quotes_list = []
    authors_details = {}
    next_page = '/'

    while next_page:
        print(f"Скрапінг сторінки: {next_page}")
        response = requests.get(BASE_URL + next_page)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        quotes = soup.find_all('div', class_='quote')
        
        for q in quotes:
            author_name = q.find('small', class_='author').text
            quotes_list.append({
                "tags": [tag.text for tag in q.find_all('a', class_='tag')],
                "author": author_name,
                "quote": q.find('span', class_='text').text.strip()
            })
            
          
            if author_name not in authors_details:
                author_url = q.find('a')['href']
                authors_details[author_name] = get_author_details(author_url)
        
        next_button = soup.find('li', class_='next')
        next_page = next_button.find('a')['href'] if next_button else None

    
    with open('quotes.json', 'w', encoding='utf-8') as f:
        json.dump(quotes_list, f, ensure_ascii=False, indent=2)
        
    with open('authors.json', 'w', encoding='utf-8') as f:
        json.dump(list(authors_details.values()), f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    scrape_quotes()
    print("Скрапінг завершено! Файли quotes.json та authors.json готові.")