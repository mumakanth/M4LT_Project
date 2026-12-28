""""""
"""
Template for implementing StrategyLearner  (c) 2016 Tucker Balch

Copyright 2018, Georgia Institute of Technology (Georgia Tech)
Atlanta, Georgia 30332
All Rights Reserved

Template code for CS 4646/7646

Georgia Tech asserts copyright ownership of this template and all derivative
works, including solutions to the projects assigned in this course. Students
and other users of this template code are advised not to share it with others
or to make it available on publicly viewable websites including repositories
such as github and gitlab.  This copyright statement should not be removed
or edited.

We do grant permission to share solutions privately with non-students such
as potential employers. However, sharing with other current or future
students of CS 7646 is prohibited and subject to being investigated as a
GT honor code violation.

-----do not edit anything above this line---

Student Name: Mahi Umakanth(replace with your name)
GT User ID: mumakanth3 (replace with your User ID)
GT ID: 903789338 (replace with your GT ID)
"""

import datetime as dt
import random
import pandas as pd
import util as ut
import BagLearner as bl
import RTLearner as rt
import indicators as ind
from util import get_data, plot_data
import numpy as np

class StrategyLearner(object):
    """
    A strategy learner that can learn a trading policy using the same indicators used in ManualStrategy.

    :param verbose: If “verbose” is True, your code can print out information for debugging.
        If verbose = False your code should not generate ANY output.
    :type verbose: bool
    :param impact: The market impact of each transaction, defaults to 0.0
    :type impact: float
    :param commission: The commission amount charged, defaults to 0.0
    :type commission: float
    """
    # constructor
    def __init__(self, verbose=False, impact=0.0, commission=0.0):
        """
        Constructor method
        """
        self.verbose = verbose
        self.impact = impact
        self.commission = commission
        self.trade_amount = 0
        self.Bag = bl.BagLearner(learner = rt.RTLearner,kwargs = {"leaf_size" : 50}, bags =50,boost = False,verbose = False)
        self.bbo_window = 2
        self.sma_window = 40
        self.opt_data_x= []

    # this method should create a QLearner, and train it for trading
    def add_evidence(
        self,
        symbol="IBM",
        sd=dt.datetime(2008, 1, 1),
        ed=dt.datetime(2009, 1, 1),
        sv=10000,
    ):
        """
        Trains your strategy learner over a given time frame.

        :param symbol: The stock symbol to train on
        :type symbol: str
        :param sd: A datetime object that represents the start date, defaults to 1/1/2008
        :type sd: datetime
        :param ed: A datetime object that represents the end date, defaults to 1/1/2009
        :type ed: datetime
        :param sv: The starting value of the portfolio
        :type sv: int
        """

        # add your code to do learning here
        dates = pd.date_range(sd, ed)
        prices = get_data([symbol], dates, addSPY=False).dropna()

        self.grid_optimizer(prices,dates,symbol,sv)
        self.bag_runner(prices,dates,symbol,sv,1)



    # this method should use the existing policy and test it against new data
    def testPolicy(
        self,
        symbol="IBM",
        sd=dt.datetime(2009, 1, 1),
        ed=dt.datetime(2010, 1, 1),
        sv=10000,
    ):
        """
        Tests your learner using data outside of the training data

        :param symbol: The stock symbol that you trained on on
        :type symbol: str
        :param sd: A datetime object that represents the start date, defaults to 1/1/2008
        :type sd: datetime
        :param ed: A datetime object that represents the end date, defaults to 1/1/2009
        :type ed: datetime
        :param sv: The starting value of the portfolio
        :type sv: int
        :return: A DataFrame with values representing trades for each day. Legal values are +1000.0 indicating
            a BUY of 1000 shares, -1000.0 indicating a SELL of 1000 shares, and 0.0 indicating NOTHING.
            Values of +2000 and -2000 for trades are also legal when switching from long to short or short to
            long so long as net holdings are constrained to -1000, 0, and 1000.
        :rtype: pandas.DataFrame
        """
        dates = pd.date_range(sd, ed)
        prices = get_data([symbol], dates, addSPY=False).dropna()
        bbo = ind.bollinger_bands(prices,window = self.bbo_window)
        ppo = ind.ppo(prices,)
        sma = prices/ind.sma(prices,self.sma_window)-1
        data_x = []

        positions = 0
        for i in range (len(sma)):
            data_x.append([bbo.iloc[i,0],ppo.iloc[i,0],sma.iloc[i,0]])

        data_x = np.array(data_x)
        test_y = self.Bag.query(data_x)

        trades = pd.DataFrame(self.share_conv(test_y),index = prices.index,columns=[symbol])

        self.trade_amount = (trades[symbol] != 0).sum()

        return trades



    def share_conv(self,policy):
        s = []
        shares = 0
        for i in range(len(policy)):
            s.append(policy[i]*1000 - shares)
            shares = policy[i] * 1000
        return s

    def portfolio_calc(self,port,symbol= "JPM",cash = 100000):
        dates = port.index
        prices = get_data([symbol], dates, addSPY=False).dropna()
        daily_val = []
        shares = 0
        vals = port[symbol].to_numpy()
        for i in range(len(vals)):
            shares += vals[i]

            if vals[i] == 0:
                trade_cost = 0
            else:
                trade_cost = abs(vals[i]) * prices[symbol].iloc[i]*self.impact + self.commission
            cash = cash - vals[i] * prices[symbol].iloc[i] - trade_cost
            port_vals = cash + shares *prices[symbol].iloc[i]
            daily_val.append(port_vals)
        return pd.Series(daily_val, index=port.index)

    def grid_optimizer(self,prices,dates,symbol = "IBM",sv=100000):
        param = {
        "SMA":[2,5,10,20],
        "BBO":[2,5,10,20],
        }
        best_score = -100000
        best_vals = [0,0,0]
        for sma in param["SMA"]:
            for bbo in param["BBO"]:
                self.sma_window=sma
                self.bbo_window = bbo
                split = .80
                self.bag_runner(prices,dates,symbol,sv,split)
                predictions = self.Bag.query(self.opt_data_x)
                trades = pd.DataFrame(self.share_conv(predictions),index=prices.index[int(len(prices)*split):],columns=[symbol])
                portvals = self.portfolio_calc(trades, symbol, sv)

                #For the record and you may check the sr implementation was the one I implemented from my optimizer project.
                portVals = portvals.to_numpy()

                dailyReturns = portVals.copy()
                dailyReturns[1:] = (portVals[1:] / portVals[:-1]) - 1
                dailyReturns = dailyReturns[1:]

                adr = dailyReturns.mean()
                sddr = dailyReturns.std(ddof=1)

                if sddr > 0:
                    score = adr / sddr * np.sqrt(252.0)
                else:
                    score = -100000 #Set it this way so it can never be a score.

                if score > best_score:
                    best_score = score
                    best_vals[0] = sma
                    best_vals[1] = bbo
        self.sma_window= best_vals[0]
        self.bbo_window = best_vals[1]

    def bag_runner(self,prices,dates,symbol="IBM",sv=10000,split = .80):
        bbo = ind.bollinger_bands(prices,window = self.bbo_window)
        ppo = ind.ppo(prices)
        sma = prices/ind.sma(prices,self.sma_window)-1

        data_y = []
        data_x = []

        n = 5
        Max = max(self.sma_window,self.bbo_window)- 1
        for i in range (Max,int(len(sma)*split) - n):
            data_x.append([bbo.iloc[i,0],ppo.iloc[i,0],sma.iloc[i,0]])
            future = prices.iloc[i+n,0] / prices.iloc[i,0] -1
            boundary =  .01909+2*(self.impact + abs(self.commission/(1000*prices.iloc[i,0])))

            if future > boundary*1.14:
                data_y.append(1)
            elif future < -boundary*.34:
                data_y.append(-1)
            else:
                data_y.append(0)

        Data_x = np.array(data_x)
        Data_y = np.array(data_y)


        self.Bag.add_evidence(Data_x,Data_y)
        if split != 1:
            opt = []
            for i in range(int(len(sma)*(split)),len(sma)):
                opt.append([bbo.iloc[i,0],ppo.iloc[i,0],sma.iloc[i,0]])
            self.opt_data_x = np.array(opt)
    def author(self):
        return "mumakanth3"
    def study_group(self):
            return "mumakanth3"

if __name__ == "__main__":
    print("Hi")
