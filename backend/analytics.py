import pandas as pd
import numpy as np
import yfinance as yf
from typing import Dict, Any, List

def calculate_rsi(data: pd.Series, periods: int = 14) -> pd.Series:
    delta = data.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=periods).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=periods).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def calculate_macd(data: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9) -> tuple[pd.Series, pd.Series]:
    exp1 = data.ewm(span=fast, adjust=False).mean()
    exp2 = data.ewm(span=slow, adjust=False).mean()
    macd = exp1 - exp2
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    return macd, signal_line

def get_history_by_period(ticker: yf.Ticker, period: str, interval: str = "1d") -> List[Dict[str, Any]]:
    df = ticker.history(period=period, interval=interval)
    if df.empty:
        return []

    close = df['Close']
    rsi = calculate_rsi(close)

    return [
        {
            "date": str(index.date()),
            "price": round(row['Close'], 2),
            "volume": int(row['Volume']),
            "rsi": round(rsi.loc[index], 2) if not pd.isna(rsi.loc[index]) else None
        }
        for index, row in df.iterrows()
    ]

def analyze_stock(symbol: str) -> Dict[str, Any]:
    ticker = yf.Ticker(symbol)

    # We fetch a slightly longer default period to calculate indicators properly
    df = ticker.history(period="1y")

    # We will get company info and news too
    info = ticker.info
    news_raw = ticker.news

    if df.empty:
        raise ValueError(f"No data found for symbol {symbol}")

    close = df['Close']

    # Calculate indicators
    rsi = calculate_rsi(close)
    macd, macd_signal = calculate_macd(close)
    ma20 = close.rolling(window=20).mean()
    ma50 = close.rolling(window=50).mean()

    # Calculate volatility (annualized)
    returns = close.pct_change()
    volatility = returns.std() * np.sqrt(252) * 100

    # Calculate momentum (1-month return)
    momentum = (close.iloc[-1] / close.iloc[-21] - 1) * 100 if len(close) > 21 else 0

    # Determine trend
    current_rsi = rsi.iloc[-1]
    current_close = close.iloc[-1]
    current_ma20 = ma20.iloc[-1]
    current_ma50 = ma50.iloc[-1]

    trend = "neutral"
    if current_close > current_ma20 and current_ma20 > current_ma50 and current_rsi > 50:
        trend = "bullish"
    elif current_close < current_ma20 and current_ma20 < current_ma50 and current_rsi < 50:
        trend = "bearish"

    # Format news
    news_list = []
    for item in news_raw[:5]:  # Get top 5 news
        content = item.get('content', {})
        if content:
            news_list.append({
                "title": content.get('title', ''),
                "publisher": content.get('provider', {}).get('displayName', ''),
                "link": content.get('clickThroughUrl', {}).get('url', ''),
                "publish_time": content.get('pubDate', ''),
            })

    # Prepare historical data points
    # 1mo, 6mo, 1y, 5y
    history_1m = [
        {
            "date": str(index.date()),
            "price": round(row['Close'], 2),
            "volume": int(row['Volume']),
            "rsi": round(rsi.loc[index], 2) if not pd.isna(rsi.loc[index]) else None
        }
        for index, row in df.tail(30).iterrows()
    ]

    history_6m = [
        {
            "date": str(index.date()),
            "price": round(row['Close'], 2),
            "volume": int(row['Volume']),
            "rsi": round(rsi.loc[index], 2) if not pd.isna(rsi.loc[index]) else None
        }
        for index, row in df.tail(180).iterrows()
    ]

    history_1y = [
        {
            "date": str(index.date()),
            "price": round(row['Close'], 2),
            "volume": int(row['Volume']),
            "rsi": round(rsi.loc[index], 2) if not pd.isna(rsi.loc[index]) else None
        }
        for index, row in df.iterrows()
    ]

    return {
        "symbol": symbol,
        "current_price": round(current_close, 2),
        "trend": trend,
        "company_info": {
            "name": info.get('longName', symbol),
            "sector": info.get('sector', 'N/A'),
            "industry": info.get('industry', 'N/A'),
            "market_cap": info.get('marketCap', None),
            "pe_ratio": info.get('trailingPE', None),
            "forward_pe": info.get('forwardPE', None),
            "book_value": info.get('bookValue', None),
            "price_to_book": info.get('priceToBook', None),
            "dividend_yield": info.get('dividendYield', None),
            "summary": info.get('longBusinessSummary', 'No description available.')
        },
        "ownership": {
            "institutions_percent": info.get('heldPercentInstitutions', None),
            "insiders_percent": info.get('heldPercentInsiders', None),
            "float_shares": info.get('floatShares', None),
            "shares_outstanding": info.get('sharesOutstanding', None)
        },
        "news": news_list,
        "indicators": {
            "rsi": round(current_rsi, 2) if not pd.isna(current_rsi) else None,
            "macd": round(macd.iloc[-1], 2) if not pd.isna(macd.iloc[-1]) else None,
            "ma20": round(current_ma20, 2) if not pd.isna(current_ma20) else None,
            "ma50": round(current_ma50, 2) if not pd.isna(current_ma50) else None,
            "volatility": round(volatility, 2) if not pd.isna(volatility) else None,
            "momentum": round(momentum, 2)
        },
        "history": history_1m, # Keeping this for backwards compatibility
        "historical_data": {
            "1M": history_1m,
            "6M": history_6m,
            "1Y": history_1y
        }
    }
