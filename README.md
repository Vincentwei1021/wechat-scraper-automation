# WeChat Scraper Automation  
This repository automates scraping articles from a WeChat public account and stores the results in a JSON file. It includes a Python scraper script, a scheduling script, and a GitHub Actions workflow to run the scraper daily.  

## Features  
- **Python scraper**: Fetches recent articles from a specified WeChat public account using requests and BeautifulSoup.  
- **Daily scheduler**: Uses the schedule library to run the scraper locally once per day.  
- **GitHub Actions workflow**: Automates the scraping process by running the scraper daily on GitHub’s infrastructure and committing the updated JSON file back to the repository.  

## Setup  
1. **Clone the repository** and install dependencies:  
   ```  
   pip install requests beautifulsoup4 schedule  
   ```  
   or manually install `requests`, `beautifulsoup4` and `schedule`.  
2. **Configure the target account**: Edit `wechat_scraper.py` and set the `account_url` variable to the URL of the WeChat public account you want to scrape.  
3. **Run the scraper locally** (optional):  
   ```  
   python wechat_scraper.py  
   ```  
   The script will create a `data/wechat_results.json` file with the scraped articles and a timestamp.  
4. **Run the scheduler locally** (optional):  
   ```  
   python schedule_scraper.py  
   ```  
   This script uses the schedule library to call `wechat_scraper.py` every day at midnight.  

## GitHub Actions  
The repository includes a workflow at `.github/workflows/daily-scrape.yml` that runs the scraper every day at 00:00 UTC. The workflow installs the required dependencies, executes the scraper, and commits the updated JSON results back to the repository automatically. You can modify the cron expression in the workflow file to change when the job runs.  

## Safety and Legal Notes  
- **Respect terms of service**: WeChat’s terms of service and local laws may restrict scraping or automated access. Ensure that you are authorized to fetch content from the public account and comply with all applicable rules.  
- **Ethical use**: Use this tool for educational or personal purposes only. Do not distribute scraped data without permission, and avoid scraping private or copyrighted content.  
- **Rate limits**: Be mindful of request frequency. The provided script fetches a single page per run; excessive requests could lead to your IP being rate‑limited or blocked. Adjust scheduling accordingly.  
- **Data privacy**: Do not store or publish personal or sensitive data. The scraper is designed for publicly available article metadata (title and link) only.
