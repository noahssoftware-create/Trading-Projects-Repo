import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np 
from scipy.stats import norm

df = pd.read_csv('NASDAQ_SPY_data.csv')

df['Date'] = pd.to_datetime(df['Date'])
df = df.sort_values('Date')

df['Intraday_returns'] = (df['Close'] - df['Open']) / df['Open']
df['Daily_returns'] = df['Close'].pct_change()

print('===SPY Data Stats===')
print('Close to open Data Returns:')
print(df['Intraday_returns'].describe())
print('Close to close Data returns:')
print(df['Daily_returns'].describe())

intraday_returns = df['Intraday_returns'].dropna()

plt.figure(figsize=(10,6))
plt.hist(intraday_returns, bins=50,density=True,alpha=0.7, color='steelblue', label='SPY Intraday Returns')
creates_line = np.linspace(intraday_returns.min(), intraday_returns.max(),200)
normal_curve = norm.pdf(creates_line,intraday_returns.mean(),intraday_returns.std())
plt.plot(creates_line, normal_curve, 'r--', linewidth=2, label='Normal Distribution')
plt.title('SPY intrday Bellcurve')
plt.xlabel('Percentage change in a day')
plt.ylabel('amount of days?')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()