import datetime as dt
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from util import get_data, plot_data

# SMA- Simple Moving Average
# The specific condition(s) that would trigger entering a long position is when the price crosses above that days SMA value.
# The specific condition(s) that would trigger entering a short position is when the price crosses below that days SMA value coupled with other indicator.
# The specific condition(s) that would trigger entering a cash position is when the price crosses below that days SMA value.
# Trade Confirmation: All of the other indicators specified below work to do this.
# Filters: All of the other indicators specified below work to do this.
def sma(prices,window = 20):
    # To calculate the SMA. We use the window which indicates the amount of days we are using. Then from the day we are calculating, we stepback those amount of days, add up all the prices, and then divide by the amount to get the sma for the day. \
    sma = prices.rolling(window).mean()
    return sma

# Bollinger Bands %
# The specific condition(s) that would trigger entering a long position is %B falls below 0
# The specific condition(s) that would trigger entering a short position is that %B rises above 1.
# The specific condition(s) that would trigger entering a cash position is that %B returns to .5.
# Trade Confirmation: All of the other indicators specified below work to do this.
# Filters: All of the other indicators specified below work to do this.
def bollinger_bands(prices,window = 20):
    SMA = sma(prices,window)
    std_dev = prices.rolling(window).std()*2
    upper = SMA + std_dev
    lower = SMA - std_dev
    Bollinger = (prices - lower)/(upper-lower)
    return Bollinger

# ROC- Rate of Change
# The specific condition(s) that would trigger entering a long position is when ROC goes above 0
# The specific condition(s) that would trigger entering a short position is when ROC goes below 0
# The specific condition(s) that would trigger entering a cash position is when ROC goes to 0,
# Trade Confirmation: All of the other indicators specified below work to do this.
# Filters: All of the other indicators specified below work to do this.
def roc(prices,periods = 10):
    ROC = (prices/(prices.shift(periods))-1) * 100
    return ROC

# Stochastic-  TODO DESCRIPTION BELOW
# The specific condition(s) that would trigger entering a long position is that %K passes 20% line after falling.
# The specific condition(s) that would trigger entering a short position is that %K dips below 80 after climbing for a while
# The specific condition(s) that would trigger entering a cash position is that %K moves back to 50
# Trade Confirmation: All of the other indicators specified below work to do this.
# Filters: All of the other indicators specified below work to do this.
def stochastic(prices,symbol = 'JPM',periods = 14):
    high = get_data([symbol],prices.index,False,'High')
    low = get_data([symbol],prices.index,False,'Low')
    close = get_data([symbol],prices.index,False,'Close')
    High = high.rolling(periods).max()
    Low = low.rolling(periods).min()

    Stochastic = (close-Low)/(High-Low) *100
    return Stochastic


# PPO- Percentage Price Indicator
# The specific condition(s) that would trigger entering a long position is when PPO goes above 0
# The specific condition(s) that would trigger entering a short position is when PPO goes below 0.
# The specific condition(s) that would trigger entering a cash position is when PPO approaches 0.
# Trade Confirmation: All of the other indicators specified below work to do this.
# Filters: All of the other indicators specified below work to do this.
def ppo(prices):
    fast = prices.ewm(span=12).mean()
    slow = prices.ewm(span=26).mean()
    PPO = (fast-slow)/slow * 100
    return PPO

if __name__ == "__main__":
    import datetime as dt

    symbol = "JPM"
    sd = dt.datetime(2012, 1, 1)
    ed = dt.datetime(2012, 12, 31)

    dates = pd.date_range(sd, ed)
    prices = get_data([symbol], dates, addSPY=False).dropna()

def author():
    return "mumakanth3"

def study_group():
    return "mumakanth3"

# Credits page. I only used documentation and google searches to help me generate my code. FOr instance, I created a rough idea of how I wanted my tables, graphs, or function algorithms to be created. Then I would go into google and ask for help finding pandas libraries or plt library help to help implement my vision. At the most google would split out example help of how these packages and functions work with their own example. What I did was to help understand how those functions worked and then implemented them using my own ideas and methodologies. I did NOT Copy or ask for help creating code for me to use.
