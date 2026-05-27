# Comments Analyzer

A desktop application for analyzing and extracting sentiment from Facebook post comments related to specific topics (earthquakes and sports).

## Features

- **Web Scraping**: Automatically scrapes comments from Facebook posts
- **Category Detection**: Identifies if posts are about earthquakes or sports
- **Sentiment Analysis**: Analyzes comment sentiment using NLP (Positive, Negative, Neutral)
- **User-Friendly GUI**: Dark-themed desktop interface built with CustomTkinter
- **Results Display**: Shows analyzed comments with their corresponding sentiment in a table format

## Requirements

- Python 3.7+
- `requests` - HTTP library for web requests
- `beautifulsoup4` - Web scraping library
- `nltk` - Natural Language Toolkit for sentiment analysis
- `customtkinter` - Modern GUI framework
- `Pillow` - Image processing library

## Installation

1. Clone or download this project
2. Install required dependencies:
```bash
pip install requests beautifulsoup4 nltk customtkinter pillow
```

3. Download NLTK data for sentiment analysis:
```python
import nltk
nltk.download('vader_lexicon')
```

4. Ensure the `emotion.png` image file is in the same directory as the script

## Usage

1. Run the application:
```bash
python task_leb.py
```

2. Enter a Facebook post URL in the input field
3. Click the "Analyze" button
4. The application will:
   - Fetch comments from the post
   - Check if the post is about earthquakes or sports
   - Perform sentiment analysis on the first 3 comments
   - Display the results in a results table

5. Click "Back" to analyze another post

## Supported Topics

- **Earthquakes**: earthquake, quake, seismic, tremor, magnitude, epicenter, etc.
- **Sports**: football, soccer, basketball, baseball, Olympics, FIFA World Cup, NBA, NFL, etc.

## How It Works

1. **Scraping**: Sends an HTTP request with a browser user-agent to fetch the Facebook post HTML
2. **Parsing**: Extracts comments from the HTML response using BeautifulSoup and regex
3. **Classification**: Checks if comments contain keywords from earthquake or sports categories
4. **Sentiment Analysis**: Uses NLTK's Sentiment Intensity Analyzer (VADER) to determine sentiment polarity
5. **Display**: Shows the analyzed comments with their sentiments in an interactive table

## Limitations

- Only supports analyzing posts about earthquakes and sports
- Facebook may have rate limits or access restrictions on web scraping
- Requires a valid Facebook post URL to work properly

## License

Free to use for educational purposes.
