# Stock Historical Data Analysis System
A Python-based stock historical data analysis project.
This project analyzes historical stock price data using Python, Pandas, and Matplotlib.
The system can calculate stock performance indicators, compare multiple stocks, generate visualization charts, and export analysis results.
## Features
### Single Stock Analysis
The system provides:
- Basic information analysis
    - Trading days
    - Highest price
    - Lowest price
    - Average price
- Price movement analysis
    - Daily change
    - Daily return rate
    - Number of rising and falling days
    - Maximum daily gain/loss
- Trading volume analysis
    - Top trading volume days
- Technical indicators
    - Moving Average (MA5)
    - Latest price comparison with MA5
### Stock Comparison
The system supports comparison between multiple stocks:
- Calculate cumulative return
- Compare average trading volume
- Visualize return trends
### Data Visualization
Charts include:
- Stock price trend
- Moving average line
- Trading volume
- Daily return rate
## Project Structure
```text
StockAnalysisSystem/

│
├── main.py
│
├── loadData.py
│   Load CSV stock data
│
├── analysis_input.py
│   Input validation
│
├── analyzeBasic.py
│   Basic statistics analysis
│
├── analyzeChange.py
│   Price change analysis
│
├── analyzeVolume.py
│   Trading volume analysis
│
├── analyzeLatest.py
│   Latest price and MA analysis
│
├── compare_stock.py
│   Multiple stock comparison
│
├── drawCharts.py
│   Data visualization
│
├── images
│   stock_analysis.png
│   compare_analysis.png
│
├── saveData.py
│   Save results into JSON
│
├── stockData.csv
│   Historical stock dataset
│
└── README.md
```
## Technologies
- Python 3
- Pandas
- Matplotlib
- JSON
- CSV
## Example Workflow

Input stock name

↓

Load historical data

↓

Analyze price and volume

↓

Generate charts

↓

Export analysis results

## Example Output
Basic analysis:

Trading days: 106

Highest price:
xxx

Lowest price:
xxx

Average price:
xxx

![stock analysis result](images/stock_analysis.png)

Comparison:

Stock A return: xx%

Stock B return: xx%

Ranking:

1. Stock A
2. Stock B

![stock comparison result](images/compare_analysis.png)

## Data Format
Example CSV:

date,stock,price,volume

2025-01-01,AAPL,100,20000

2025-01-02,AAPL,102,25000

## Learning Objectives
This project helped me practice:
- Data processing with Pandas
- Financial data analysis
- Data visualization
- Modular programming
- Basic quantitative analysis workflow
## Future Improvements
Future plans:
- Connect real stock market data API
- Automatically update historical data
- Add technical indicators:
    - RSI
    - MACD
    - Bollinger Bands
- Build a quantitative trading analysis framework
## Author
Python + Financial Engineering learning project.