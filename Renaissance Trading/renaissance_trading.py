import pandas as pd
import matplotlib.pyplot as plt

try:
    #Load csv
    print("About to load CSV...")
    df = pd.read_csv("NASDAQ_SPY_data.csv")

    #Sort data by date
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date', ascending=True).reset_index(drop=True)

    #Structure of the Chart
    print("Data type:", type(df))
    print("DataFrame Shape:", df.shape)
    plt.figure(figsize=(12,6))
    plt.plot(df['Date'], df['Close/Last']) 
    plt.title("Closing Data over time of SPY")
    plt.xlabel("Time")
    plt.ylabel("Price")
    plt.grid(True)
    plt.show()
except Exception as e:
    print("ERROR loading CSV:", e)
    print("Error type:", type(e).__name__)