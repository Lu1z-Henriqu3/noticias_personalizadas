# Notícias Personalizadas 📰

A Python application that fetches personalized news articles based on your selected theme and country/language preferences.

## 🎯 Project Overview

**Noticias Personalizadas** is a command-line tool that allows you to search and retrieve news articles from the web using the [GNews API](https://gnews.io/). The application supports multiple themes and languages, making it easy to stay informed about topics that matter to you in your preferred language.

### Current Supported Locales
- 🇺🇸 **United States** (English)
- 🇧🇷 **Brazil** (Portuguese)

## ✨ Features

- **Multiple Themes**: Choose from 5 different news categories:
  - Technology / Tecnologia
  - Science / Ciência
  - Healthy / Saúde
  - Gastronomy / Gastronomia
  - Politics / Política

- **Multi-Language Support**: Automatically translates themes and fetches news in your selected language
- **Interactive Selection**: User-friendly prompts to select preferred theme and country
- **Save to File**: Retrieved articles are automatically saved to `data/news.txt`
- **API Integration**: Uses GNews API for reliable and up-to-date news sources

## 📋 Requirements

- Python 3.14+
- `requests` - HTTP library for API calls
- `python-dotenv` - Environment variable management

## 🚀 Installation

1. **Clone or navigate to the project directory**:
   ```bash
   cd noticias_personalizadas
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv .venv
   # On Windows
   .\.venv\Scripts\Activate
   # On macOS/Linux
   source .venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   # or with uv
   uv sync
   ```

4. **Set up API Key**:
   - Create a `.env` file in the project root
   - Add your GNews API key:
     ```
     API_KEY=your_api_key_here
     ```
   - Get your free API key from [gnews.io](https://gnews.io/)

## 📖 Usage

Run the application:
```bash
python main.py
```

### Interactive Flow

1. **Select a Theme** (1-5):
   - Follow the on-screen menu to choose your preferred news category
   
2. **Select a Country** (1-2):
   - Choose between supported countries:
     - 1. US (English)
     - 2. BR (Portuguese)

3. **Retrieve Articles**:
   - The app fetches up to 5 articles matching your criteria
   - Articles are automatically saved to `data/news.txt`
   - Results are displayed in the console

## 📁 Project Structure

```
noticias_personalizadas/
├── main.py                           # Entry point of the application
├── README.md                         # This file
├── pyproject.toml                    # Project metadata and dependencies
├── .env                              # API configuration (not in repo)
├── news_requests/
│   ├── data_gathering.py             # Core logic for fetching and processing news
│   └── news_sources/
│       ├── br.json                   # Brazilian news sources database
│       └── us.json                   # US news sources database
└── data/
    └── news.txt                      # Output file with retrieved articles
```

## ⚙️ Configuration

### Supported Themes
Each theme has translations for different languages:

| Theme | English | Portuguese |
|-------|---------|------------|
| 1 | technology | tecnologia |
| 2 | science | ciência |
| 3 | healthy | saúde |
| 4 | gastronomy | gastronomia |
| 5 | politics | política |

### Supported Countries
- **US**: English language (en)
- **BR**: Portuguese language (pt)

## 🔧 Extending the Application

### Adding a New Language/Country

1. Add the country code to `countrys` list in `data_gathering.py`
2. Add language mapping to `country_lang` dictionary
3. Add theme translations to `theme_translations` dictionary
4. Create a corresponding JSON file in `news_sources/` with news domain sources

⚠️ **IMPORTANT**: When adding theme translations, **do not use accents or special characters** in the translated words. The GNews API will reject queries with accented characters. Always use plain ASCII characters.

### Example: Adding Spanish (Mexico)

```python
countrys = ["us", "br", "mx"]

country_lang = {
    "us": "en",
    "br": "pt",
    "mx": "es",
}

theme_translations = {
    # ... existing translations ...
    "es": {
        "technology": "tecnologia",      # NOT "tecnología"
        "science": "ciencia",            # NOT "ciencia" with accent
        "healthy": "salud",              # NOT "salud"
        "gastronomy": "gastronomia",     # NOT "gastronomía"
        "politics": "politica"           # NOT "política"
    }
}
```

Then create `news_sources/mx.json` with Mexican news sources.

## 📝 Example Output

Articles are saved with the following format:
```
Title: {article_title}
Source: {source_name}
URL: {article_url}
Published: {publication_date}
Description: {article_description}

---
```

## 🐛 Troubleshooting

### "API_KEY not found in .env"
- Ensure you've created a `.env` file with a valid API key
- The `.env` file should be in the news_sources directory

### "No news found"
- The API didn't return results for that theme/language combination
- Try a different theme or verify your API key is active

### Connection errors
- Check your internet connection
- Verify the GNews API is operational at [gnews.io](https://gnews.io/)

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

## 📞 Support

For issues or questions, please open an issue in the repository.

---

**Happy reading!** 📚✨