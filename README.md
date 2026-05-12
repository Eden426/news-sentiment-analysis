# News Sentiment Analysis

## Project Overview

This project analyzes financial news headlines and historical stock price data. The main goal is to understand publication patterns, identify important financial topics, and perform quantitative stock price analysis using technical indicators.

The project is part of the 10 Academy Cohort 9 intermediate submission.

## Business Objective

The business objective is to explore how financial news and stock market data can support investment decision-making. The project begins with exploratory data analysis of financial news headlines and continues with technical analysis of stock price data.

## Project Structure

```text
news-sentiment-analysis/
├── notebooks/
│   ├── 01_task1_eda.ipynb
│   └── 02_task2_quantitative_analysis.ipynb
├── src/
│   ├── data_loader.py
│   ├── text_analysis.py
│   └── technical_indicators.py
├── tests/
│   └── test_basic.py
├── .github/
│   └── workflows/
│       └── unittests.yml
├── README.md
├── requirements.txt
└── .gitignore

## Local Data Files

Raw and processed datasets are stored locally and are not pushed to GitHub.

Expected raw files:

```text
data/raw/
├── raw_analyst_ratings.csv
├── NVDA.csv
├── AAPL.csv
├── AMZN.csv
├── GOOG.csv
└── META.csv
```

Expected processed files after running notebooks:

```text
data/processed/
├── nvda_with_indicators.csv
├── aapl_with_indicators.csv
├── amzn_with_indicators.csv
├── goog_with_indicators.csv
├── meta_with_indicators.csv
├── task3_sentiment_return_correlation.csv
└── task3_return_by_sentiment_category.csv
```

The `data/raw/`, `data/processed/`, and `figures/` folders are ignored using `.gitignore`.

## Task 1: Exploratory Data Analysis

Task 1 focuses on financial news exploratory data analysis using `raw_analyst_ratings.csv`.

The notebook includes:

- Loading financial news data
- Cleaning and preparing the dataset
- Checking missing values and duplicate records
- Descriptive statistics for headline length
- Publisher activity analysis
- Publication date and time analysis
- Stock coverage analysis
- Keyword and phrase extraction using NLP techniques

## Task 2: Quantitative Analysis

Task 2 focuses on historical stock price analysis for:

- NVDA
- AAPL
- AMZN
- GOOG
- META

The notebook includes:

- Loading historical stock price datasets
- Cleaning and validating stock price data
- Checking missing values, duplicate rows, and date ranges
- Calculating Simple Moving Average
- Calculating Exponential Moving Average
- Calculating Relative Strength Index
- Calculating MACD
- Calculating daily returns
- Visualizing closing price trends
- Visualizing moving averages
- Visualizing RSI
- Visualizing MACD
- Visualizing daily return distributions
- Visualizing daily returns over time
- Visualizing trading volume
- Visualizing rolling volatility
- Comparing normalized closing prices
- Calculating daily return correlation across selected stocks

## Task 3: Sentiment and Stock Return Correlation

Task 3 connects financial news sentiment with daily stock returns.

The notebook includes:

- Filtering financial news for selected stock symbols
- Calculating sentiment scores using TextBlob
- Classifying headlines as positive, neutral, or negative
- Aligning news publication dates with stock trading dates
- Aggregating average daily sentiment by stock
- Merging sentiment data with daily stock returns
- Calculating Pearson correlation between sentiment and daily returns
- Visualizing sentiment distribution by stock
- Visualizing average daily sentiment
- Visualizing correlation results
- Creating scatter plots of sentiment versus returns
- Comparing average returns by sentiment category

## Modular Programming

Reusable functions are stored inside the `src/` folder.

- `data_loader.py`: functions for loading and cleaning news and stock datasets
- `text_analysis.py`: functions for keyword extraction and TF-IDF analysis
- `technical_indicators.py`: functions for SMA, EMA, RSI, MACD, and daily returns

This structure keeps the notebooks organized and makes the code reusable.

## GitHub Workflow

The project includes a GitHub Actions workflow file:

```text
.github/workflows/unittests.yml
```

The workflow runs basic Python unit tests whenever code is pushed or a pull request is opened.

## Branching Strategy

The project uses separate branches for each task:

- `main`
- `task-1`
- `task-2`
- `task-3`

Each task is developed on its own branch and merged into `main` through a pull request.

## How to Run

Create and activate the Anaconda environment:

```bash
conda create -n news-sentiment python=3.12 -y
conda activate news-sentiment
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Open Jupyter Notebook:

```bash
jupyter notebook
```

Run notebooks in this order:

```text
1. notebooks/01_task1_eda.ipynb
2. notebooks/02_task2_quantitative_analysis.ipynb
3. notebooks/03_task3_sentiment_correlation.ipynb
```

## Requirements

The main Python libraries used are:

- pandas
- numpy
- matplotlib
- scikit-learn
- jupyter
- ipykernel
- pytest
- textblob
- yfinance
- pynance

## Report

The final report is prepared separately as a PDF document. It summarizes the business objective, methodology, visual analysis, sentiment correlation results, limitations, recommendations, and next steps.

## Author

Eden Nigatu