import TheoreticallyOptimalStrategy as tos
import indicators as ind
import datetime as dt
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from util import get_data, plot_data

if __name__ == "__main__":  		  	   		 		  		  		  		    	 		 		   		 		  
    # Theoretical Optimal Strategy

    # Generate trades
    trades = tos.testPolicy('JPM', dt.datetime(2008, 1, 1),dt.datetime(2009, 12, 31),100000)
    benchmark = tos.baseline(trades)

    #Normalizing Returns
    trades_return = tos.dailyReturns(trades,symbol="JPM",sv= 100000)
    benchmark_return = tos.dailyReturns(benchmark,symbol="JPM",sv= 100000)

    #Table
    trades_cr = trades_return.iloc[-1,0] - 1
    benchmark_cr = benchmark_return.iloc[-1,0] - 1

    trades_daily_returns = (trades_return/trades_return.shift(1))-1
    benchmark_daily_returns = (benchmark_return/benchmark_return.shift(1))-1

    trades_mean =trades_daily_returns.mean().iloc[0]
    trades_std = trades_daily_returns.std().iloc[0]

    benchmark_mean =benchmark_daily_returns.mean().iloc[0]
    benchmark_std = benchmark_daily_returns.std().iloc[0]

    column = ["Statistics Measured","Optimized Portfolio", "Bench Mark"]
    table_data = [
    ["Cumulative Returns", f"{trades_cr:.6f}", f"{benchmark_cr:.6f}"],
    ["Mean Daily Return", f"{trades_mean:.6f}", f"{benchmark_mean:.6f}"],
    ["Standard Deviation of Daily Returns", f"{trades_std:.6f}", f"{benchmark_std:.6f}"]
    ]
    fig,ax = plt.subplots(figsize=(12, 5))
    ax.axis("off")
    table = ax.table(
    cellText=table_data,
    colLabels=column,
    loc='center',
    cellLoc='center'
    )
    ax.set_title("Data Metrics for Optimized Portfolio vs Benchmark (JPM)",y=.60)
    plt.savefig("TOS_Table.png", dpi = 300)
    plt.close()

    # Graph
    plt.figure(figsize=(12, 5))
    plt.plot(trades_return.index,trades_return,label="Normalized Optimal Strategy for JPM",color = 'Red')
    plt.plot(trades_return.index,benchmark_return,label="Normalized Benchmark Strategy for JPM",color ='purple')
    plt.title("Normalized Optimized vs Benchmark Strategy for JPM")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("Normalized Return")
    plt.savefig("TOS_Graph.png", dpi = 300)
    plt.close()


    # Table

    # Part 2: Indicators

    # SMA Graph
    dates = pd.date_range(dt.datetime(2008, 1, 1),dt.datetime(2009, 12, 31))
    prices = get_data(['JPM'], dates, addSPY=False).dropna()
    SMA = ind.sma(prices,20)

    plt.figure(figsize=(12, 5))
    plt.plot(prices.index,prices, label = "JPM", color = 'Blue')
    plt.plot(prices.index,SMA, label= "SMA", color = 'Orange')
    plt.title("SMA for JPM graph (20 days)")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("Price")
    plt.savefig("SMA.png", dpi = 300)
    plt.close()

    # Bollinger % Graph
    bollinger = ind.bollinger_bands(prices,window = 20)
    plt.figure(figsize=(12, 5))
    plt.plot(prices.index,bollinger, label= "Bollinger %", color = 'Orange')
    plt.axhline(1,label = "Upper band" ,color="red", linestyle="--")
    plt.axhline(.5,label = "Middle band" ,color="green", linestyle="--")
    plt.axhline(0,label = "Lower band" ,color="blue", linestyle="--")
    plt.title("Bollinger % for JPM graph (20 day)")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("Bollinger %")
    plt.savefig("Bollinger.png", dpi = 300)
    plt.close()

    # Rate of Change Graph
    ROC = ind.roc(prices,periods = 10)
    plt.figure(figsize=(12, 5))
    plt.plot(prices.index,ROC, label= "Rate of Change", color = 'Orange')
    plt.axhline(0,label = "Zero Line " ,color="red", linestyle="--")
    plt.title("Rate of Change for JPM Graph (10 Day)")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("Rate of Change %")
    plt.savefig("ROC.png", dpi = 300)
    plt.close()

    # Stochastic Graph
    STO = ind.stochastic(prices,'JPM',14)
    plt.figure(figsize=(12, 5))
    plt.plot(prices.index,STO, label= "Stochastic", color = 'Orange')
    plt.axhline(80,label= "Upper Line" ,color="red", linestyle="--")
    plt.axhline(20,label= "Lower Line" ,color= "green", linestyle="--")
    plt.title("Stochastic Indicator for JPM Graph (14 Day)")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("%K")
    plt.savefig("Stochastic.png", dpi = 300)
    plt.close()

    # PPO Graph
    PPO = ind.ppo(prices)
    plt.figure(figsize=(12, 5))
    plt.plot(prices.index,PPO, label= "Percentage Price Indicator", color = 'Orange')
    plt.axhline(0,label= "Zero Line" ,color="red", linestyle="--")
    plt.title("Percentage Price Indicator for JPM Graph (12 days fast, 26 days slow)")
    plt.legend()
    plt.xlabel("Date")
    plt.ylabel("PPO %")
    plt.savefig("PPO.png", dpi = 300)
    plt.close()

def author():
    return "mumakanth3"

def study_group():
    return "mumakanth3"

# Credits page. I only used documentation and google searches to help me generate my code. FOr instance, I created a rough idea of how I wanted my tables, graphs, or function algorithms to be created. Then I would go into google and ask for help finding pandas libraries or plt library help to help implement my vision. At the most google would split out example help of how these packages and functions work with their own example. What I did was to help understand how those functions worked and then implemented them using my own ideas and methodologies. I did NOT Copy or ask for help creating code for me to use.
