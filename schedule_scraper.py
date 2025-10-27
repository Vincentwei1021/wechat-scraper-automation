import schedule
import time
import subprocess


def job():
    """Run the WeChat scraper as a subprocess."""
    subprocess.run(["python", "wechat_scraper.py"], check=True)


def main():
    # Schedule the job to run daily at midnight UTC
    schedule.every().day.at("00:00").do(job)
    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    main()
