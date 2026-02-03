from models import Author, Quote

def search_quotes():
    print("Доступні команди: name: Author Name, tag:tag, tags:t1,t2, exit")
    while True:
        user_input = input("\nВведіть команду: ").strip()
        
        if user_input.lower() == 'exit':
            break
            
        if ':' not in user_input:
            print("Формат команди — команда:значення")
            continue

        command, value = user_input.split(':', 1)
        command = command.strip()
        value = value.strip()

        if command == 'name':
            author = Author.objects(fullname__icontains=value).first()
            if author:
                quotes = Quote.objects(author=author)
                for q in quotes:
                    print(f"[{author.fullname}]: {q.quote}")
            else:
                print("Автора не знайдено.")

        elif command == 'tag':
            quotes = Quote.objects(tags__icontains=value)
            for q in quotes:
                print(f"[{q.author.fullname}]: {q.quote}")

        elif command == 'tags':
            tags_list = value.split(',')
            quotes = Quote.objects(tags__in=tags_list)
            for q in quotes:
                print(f"[{q.author.fullname}]: {q.quote}")

if __name__ == "__main__":
    search_quotes()