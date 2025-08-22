
# Sports News Scraper

This repo has two small Python scripts I wrote to play around with web scraping. The idea is pretty simple:  
first grab links to sports news articles from [Fararu](https://fararu.com), and then collect the main image for each of those articles.

## What’s inside

- **scrape_news_links.py**  
  Goes through the sports news page and saves all article links into a text file (`news_links.txt`).

- **scrape_news_images.py**  
  Reads those links and tries to pull out the main image of each article. Results are saved in `news_images.txt`.

## How to use

1. Clone/download the repo.  
2. Install the dependencies from the `requirements.txt` file:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the first script:
   ```bash
   python scrape_news_links.py
   ```
   It will create `news_links.txt`.

4. Then run:
   ```bash
   python scrape_news_images.py
   ```
   That will create `news_images.txt`.

## Notes

- The code is kept very straightforward, no fancy stuff.  
- If the website changes its structure, the scraping logic might need an update.  
- This project was made for practice and learning. Don’t use it for anything commercial.

## Possible improvements

Things I might add later:
- Save results in CSV/JSON  
- Auto-download images  
- Run on a schedule (cron job, task scheduler, etc.)

---