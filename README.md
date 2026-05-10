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