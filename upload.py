import json
from models import Author, Quote

def load_data():
    # 1. Завантажуємо авторів
    with open('authors.json', 'r', encoding='utf-8') as f:
        authors_data = json.load(f)
        for data in authors_data:
            if not Author.objects(fullname=data['fullname']):
                Author(**data).save()
    print("Автори завантажені.")

    # 2. Завантажуємо цитати
    with open('quotes.json', 'r', encoding='utf-8') as f:
        quotes_data = json.load(f)
        for data in quotes_data:
            author = Author.objects(fullname=data['author']).first()
            if author:
                # Зберігаємо ObjectID автора, як вимагає завдання
                Quote(author=author, quote=data['quote'], tags=data['tags']).save()
    print("Цитати завантажені.")

if __name__ == "__main__":
    load_data()