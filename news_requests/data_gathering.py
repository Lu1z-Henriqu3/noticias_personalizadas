import requests
import os
from dotenv import load_dotenv
import json

def articles_request():

    # list of themes and countrys
    themes = ["technology", "science", "healthy", "gastronomy", "politics"]
    
    countrys = ["us", "br",]

    # Dictionary of languages from the country
    country_lang = {
    "us": "en",
    "br": "pt",
    }
    
    # Translation of themes to different languages
    theme_translations = {
        "en": {
            "technology": "technology",
            "science": "science",
            "healthy": "healthy",
            "gastronomy": "gastronomy",
            "politics": "politics"
        },
        "pt": {
            "technology": "tecnologia",
            "science": "ciencia",
            "healthy": "saude",
            "gastronomy": "gastronomia",
            "politics": "politica"
        }
    }   
    
    # Funciton to ask the user what theme he want to get articles of
    def theme_gathering():
        while True:

            print("Select a theme between 1 and 5 (use only numbers!)\n")
            print("="*20)
            print("Themes to choose:")
            print("1. technology")
            print("2. science")
            print("3. healthy")
            print("4. gastronomy")
            print("5. politics")
            print("="*20)
            print("\n")

            theme = input("Select a theme: ")
            if theme.isdigit():
                num = int(theme)
                if 1 <= num <= 5:
                    selected_theme = themes[num - 1]
                    return selected_theme
                else:
                    print("Invalid number, try again")
            else:
                print("invalid input, use only numbers!")

    # Funciton to ask the user what country he want to get articles from    
    def country_info_get():
        while True:

            print("Select the country that you wanna get the news (use only numbers!)\n")
            print("="*20)
            print("countrys to choose:")
            print("1. us")
            print("2. br")
            print("="*20)
            print("\n")

            country = input("Select a country: ")
            if country.isdigit():
                num = int(country)
                if 1 <= num <= 2:
                    selected_country = countrys[num - 1]
                    return selected_country
                else:
                    print("Invalid number, try again")
            else:
                print("invalid input, use only numbers!")
    
    # Stores the selected theme, the country, the language and sources
    selected_theme = theme_gathering()
    selected_country = country_info_get()
    selected_lang = country_lang[selected_country]
    
    # Get the translated theme based on the selected language
    translated_theme = theme_translations[selected_lang][selected_theme]

    def json_file_loader(): 
        filename = f"{selected_country}.json"
        base_dir = os.path.dirname(__file__)  
        path = os.path.join(base_dir, "news_sources", filename)

        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data
        except FileNotFoundError:
            print("File not found in ", path)
            return None
        
    sources = json_file_loader()

    # Load the .env to gather the API info
    load_dotenv()
    API_KEY = os.getenv("API_KEY")

    # Check if there is a API key insede the .env
    if not API_KEY:
        raise EnvironmentError("API_KEY not found in .env")

    # Url from API and the parameters of the search
    url = f"https://gnews.io/api/v4/search?apikey={API_KEY}"
    parameters = {
        "q": translated_theme,
        "lang": selected_lang,
        "country": selected_country,
        "max": 5,
        "domains": ",".join(sources[selected_theme]),
        "sortby": "publishedAt"
    }

    # Validate server response
    response = requests.get(url, params=parameters, headers={"Authorization": API_KEY})
    if response.status_code == 200:
        data = response.json()
        articles = data.get("articles", [])
        if not articles:
            print("No news found.")
            return []
        return articles
    else:
        print("Error trying to connect with the API:", response.status_code)
        return None
    
def article_response():
    articles = articles_request()
    if not articles:
        return "No articles to write."

    base_dir = os.path.dirname(__file__)
    file_path = os.path.normpath(os.path.join(base_dir, "..", "data", "news.txt"))

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        for article in articles:
            file.write("-" * 100 + "\n")
            file.write(article.get("title", "") + "\n")
            file.write(article.get("url", "") + "\n")
            file.write("-" * 100 + "\n\n\n")

    return f"Wrote {len(articles)} articles to {file_path}."