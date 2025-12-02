import pandas as pd
import yfinance as yf
import requests
import io

def get_wiki_tickers(url):
    """Scrapes tickers from given Wikipedia link."""

    print(f"Fetching ETF tickers from {url}...")
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        r = requests.get(url, headers=headers)
        if r.status_code != 200:
            raise Exception(f"Failed to fetch data: Status code {r.status_code}")

        df = pd.read_html(io.StringIO(r.text), match="Symbol", flavor='bs4')
        df = df[0]

        tickers = df['Symbol'].tolist()
        tickers = [ticker.replace('.', '-') for ticker in tickers]
        print(f"Successfully extracted {len(tickers)} ETF tickers.")
        return tickers
    except Exception as e:
        print(f"Error fetching ETF tickers: {e}")
        return []

def get_ticker_data(tickers, start_date, end_date):
    """Downloads adjusted close prices from yahoo finance."""

    print(f"Downloading data from {start_date} to {end_date}...")
    data = yf.download(tickers, start=start_date, end=end_date)['Close']
    data = data.dropna(how='all', axis=1)
    print(f"Data contains {data.shape[1]} tickers after dropping those with all missing values.")
    return data