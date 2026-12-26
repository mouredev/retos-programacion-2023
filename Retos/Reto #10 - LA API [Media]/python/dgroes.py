import json
import urllib.request
import urllib.parse

URL = "https://openlibrary.org/search.json?q="
# url = "https://openlibrary.org/search.json?q=the+lord+of+the+rings"
limit = "&limit=10"
lang = "+language:spa"

print("***📚Open Library API📚***\n")

search = input("🔍 Escribe el libro o autor: ")
print("")

# "+" y "caracteres" con parse.quote_plus
search = urllib.parse.quote_plus(search)

with urllib.request.urlopen(URL + search + lang + limit) as response:
    data = json.loads(response.read().decode("utf-8"))

header = f"{'Autor':<20} {'Titulo':<40} {'Publicación':<10}"
print(header)
print("-" * len(header))
for d in data["docs"]:

    autor = d.get("author_name", ["Sin dato"])[0]
    aut = autor[:16] + "..." if len(autor) > 17 else autor

    title = d.get("title", "Sin dato")
    tit = title[:36] + "..." if len(title) > 37 else title

    year = d.get("first_publish_year", "Sin dato")
    
    print(f"{aut:<20} {tit:<40} {year:<10}")
