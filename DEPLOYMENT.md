
# Deployment Guide: Streamlit Community Cloud

The easiest and best free way to deploy your Streamlit app so others can visit it is using **Streamlit Community Cloud**.

## Why this option?
-   **Free**: Forever free for public apps.
-   **Easy**: Connects directly to GitHub.
-   **No Infrastructure**: No servers to manage.

## Prerequisites
1.  **GitHub Account**: You need a free account at [github.com](https://github.com).
2.  **Git Installed**: Ensure git is installed on your computer.

## Step-by-Step Deployment

### 1. Upload Code to GitHub
First, you need to put your code into a GitHub repository.

1.  Log in to GitHub and create a **New Repository**.
    -   Name: `buffett-portfolio-tracker` (or similar).
    -   Select **Public**.
    -   Click **Create repository**.

2.  Push your code (Run these commands in your project terminal):
    ```bash
    git init
    git add .
    git commit -m "Initial commit"
    git branch -M main
    git remote add origin https://github.com/YOUR_USERNAME/buffett-portfolio-tracker.git
    git push -u origin main
    ```
    *(Replace `YOUR_USERNAME` and the URL with your actual repository URL).*

### 2. Deploy to Streamlit Cloud
1.  Go to [share.streamlit.io](https://share.streamlit.io/) and sign in with GitHub.
2.  Click **"New app"**.
3.  Select "Use existing repo".
4.  Choose your repository (`buffett-portfolio-tracker`), branch (`main`), and main file path (`app.py`).
5.  Click **"Deploy!"**.

### 3. Done!
Your app will spin up in a minute or two. You will get a public URL (like `https://buffett-portfolio-tracker.streamlit.app`) that you can share with anyone!

## Important Notes
-   **Dependencies**: Streamlit Cloud looks for `requirements.txt`. We already have this file, so it will install everything automatically.
-   **Secrets**: If you used any API keys (we currently use free data, so no keys needed), you would add them in the Streamlit Cloud "Secrets" settings.
