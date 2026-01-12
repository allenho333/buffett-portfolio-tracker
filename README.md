
# Buffett Portfolio Tracker

This application tracks the performance of **Berkshire Hathaway (BRK.B)** and provides a watchlist of its **top public holdings**. It scrapes data from Dataroma for the latest holding information and uses `yfinance` for real-time stock performance.

## Prerequisites

Before you begin, ensure you have **Python** (version 3.8 or higher) installed on your system.
You can download it from [python.org](https://www.python.org/downloads/).

## Installation & Setup

Follow these steps to set up the project locally:

### 1. Download the Project
Download the project files to a folder on your computer (e.g., `Stock_Monitoring`).

### 2. Open a Terminal
Open your terminal (Command Prompt on Windows, Terminal on Mac/Linux) and navigate to the project folder:
```bash
cd /path/to/Stock_Monitoring
```

### 3. Create a Virtual Environment (Optional but Recommended)
It's best practice to use a virtual environment to keep dependencies isolated.

**Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies
Install the required python libraries using the provided `requirements.txt`:
```bash
pip install -r requirements.txt
```

## Running the App

Once installed, you can start the application with the following command:

```bash
streamlit run app.py
```

This will automatically open the app in your default web browser (usually at `http://localhost:8501`).

## Troubleshooting

-   **Command not found**: If `streamlit` is not found, try running it as `python -m streamlit run app.py`.
-   **Port in use**: If port 8501 is taken, Streamlit will try the next available port (e.g., 8502). Look at the terminal output for the correct URL.
-   **Scraping Issues**: If the holdings list is empty or shows fallback data, the Dataroma website structure may have changed. The app is designed to fall back gracefully to a static list.

## Technologies Used
-   **Streamlit**: For the web application interface.
-   **yfinance**: For fetching historical stock data.
-   **BeautifulSoup**: For web scraping Dataroma.
-   **Plotly**: For interactive charts.
