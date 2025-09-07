import pandas as pd
import matplotlib.pyplot as plt

#Import csv into python
df = pd.read_csv('NASDAQ_SPY_data.csv')

#Sort SPY data by date
df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date').reset_index(drop=True)

#Create Structure of the Graph
