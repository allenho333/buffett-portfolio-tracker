import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
import requests
from bs4 import BeautifulSoup
from io import StringIO
# Set page config
st.set_page_config(page_title="Buffett Portfolio Tracker", layout="wide")

# Title and Header
st.title("Warren Buffett's Berkshire Hathaway Portfolio Tracker")
st.markdown("""
This app tracks the performance of **Berkshire Hathaway (BRK.B)** and a watchlist of its **top public holdings**.
""")

# --- Sidebar ---
st.sidebar.header("Settings")
period = st.sidebar.selectbox("Select History Period", ('1mo', '3mo', '6mo', '1y', '5y', 'max'))

# --- BRK.B Section ---
st.header("📈 Berkshire Hathaway (BRK.B) Performance")

ticker_symbol = 'BRK-B'
brk_data = yf.Ticker(ticker_symbol)
hist = brk_data.history(period=period)

if not hist.empty:
    current_price = hist['Close'].iloc[-1]
    prev_price = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
    daily_change = current_price - prev_price
    daily_pct = (daily_change / prev_price) * 100

    col1, col2, col3 = st.columns(3)
    col1.metric("Current Price", f"${current_price:.2f}", f"{daily_change:.2f} ({daily_pct:.2f}%)")
    
    # Plot
    fig = go.Figure()
    fig.add_trace(go.Candlestick(x=hist.index,
                    open=hist['Open'],
                    high=hist['High'],
                    low=hist['Low'],
                    close=hist['Close'],
                    name='BRK.B'))
    fig.update_layout(title=f'Berkshire Hathaway Stock Price ({period})', xaxis_title='Date', yaxis_title='Price (USD)')
    st.plotly_chart(fig, use_container_width=True)
else:
    st.error("Could not fetch data for BRK.B")

# --- Top Holdings Section ---
st.header("💼 Top Holdings Watchlist")
st.markdown("Tracking major public holdings (Approximate list)")

# Top holdings tickers (Mock list based on known top holdings)
# AAPL: Apple, BAC: Bank of America, AXP: Amex, KO: Coca-Cola, CVX: Chevron, OXY: Occidental, KHC: Kraft Heinz, MCO: Moody's




def get_buffett_holdings_scraped():
    print('get_buffett_holdings_scraped')   
    # 1. Use Dataroma (It is "Static HTML" so requests can read it)
    url = "https://dataroma.com/m/holdings.php?m=BRK"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 2. Dataroma's table always has id="grid"
        table = soup.find('table', {'id': 'grid'})
        
        if not table:
            print("Table not found")
            return [{'ticker': t, 'activity': 'N/A', 'pct_portfolio': '0'} for t in ['AAPL', 'BAC', 'AXP', 'KO', 'CVX']]

        valid_holdings = []
        rows = table.find_all('tr')
        # Skip header row if necessary, but Dataroma usually puts <th> in the first row. 
        # Check if row has <td> to be safe.
        
        for row in rows:
            cells = row.find_all('td')
            if len(cells) > 3: # Ensure enough columns
                # Column 2 (index 1): Stock Ticker/Name
                stock_text = cells[1].get_text(strip=True)
                
                # Column 3 (index 2): % of Portfolio
                pct_text = cells[2].get_text(strip=True)

                # Column 4 (index 3): Recent Activity
                activity_text = cells[3].get_text(strip=True)
                
                # Split "AAPL - Apple" to get just "AAPL"
                if '-' in stock_text:
                    ticker = stock_text.split('-')[0].strip()
                    if ticker.isalpha() and len(ticker) < 6:
                        valid_holdings.append({
                            'ticker': ticker,
                            'activity': activity_text,
                            'pct_portfolio': pct_text
                        })

        print(f"Successfully found {len(valid_holdings)} holdings.")
        return valid_holdings[:100] # Return top 100
        
    except Exception as e:
        print(f"Scraping failed: {e}")
        return [{'ticker': t, 'activity': 'N/A', 'pct_portfolio': '0'} for t in ['AAPL', 'BAC', 'AXP', 'KO', 'CVX']]



holdings = get_buffett_holdings_scraped()



print('holdings is',holdings)

holdings_data = []

for item in holdings:
    try:
        # Check if item is dict (new format) or string (fallback/legacy)
        if isinstance(item, dict):
            ticker = item.get('ticker')
            activity = item.get('activity', '')
            pct_portfolio = item.get('pct_portfolio', '')
        else:
            ticker = item
            activity = ''
            pct_portfolio = ''

        t = yf.Ticker(ticker)
        # Fast fetch of 2 days to get change
        h = t.history(period='5d') 
        if not h.empty:
            curr = h['Close'].iloc[-1]
            prev = h['Close'].iloc[-2] if len(h) > 1 else curr
            chg = curr - prev
            pct = (chg / prev) * 100
            
            # Basic info
            company_name = t.info.get('shortName', ticker)
            
            holdings_data.append({
                "Ticker": ticker,
                "Company": company_name,
                "% Portfolio": pct_portfolio, # Add to data
                "Recent Activity": activity,
                "Price": f"${curr:.2f}",
                "Change $": f"{chg:.2f}",
                "Change %": f"{pct:.2f}%",
                "Raw_Change": pct 
            })
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")

if holdings_data:
    df = pd.DataFrame(holdings_data)
    # style the dataframe? Streamlit dataframe is interactive now.
    st.dataframe(
        df[['Ticker', 'Company', '% Portfolio', 'Recent Activity', 'Price', 'Change $', 'Change %']],
        use_container_width=True
    )


    
    # Simple bar chart of holding performance today
    st.subheader("Today's Performance of Top Holdings")
    
    # Helper to clean percentage for charting
    df['Change % (Num)'] = df['Raw_Change']
    
    fig_bar = go.Figure(go.Bar(
        x=df['Ticker'],
        y=df['Change % (Num)'],
        marker_color=df['Change % (Num)'].apply(lambda x: 'green' if x >= 0 else 'red')
    ))
    fig_bar.update_layout(title="Daily % Change", yaxis_title="% Change")
    st.plotly_chart(fig_bar, use_container_width=True)

else:
    st.warning("No holdings data available.")

st.markdown("---")
st.caption("Data provided by yfinance. Disclaimer: Not financial advice. Holdings list is static and may not reflect real-time 13F filings.")
