""""""
"""MC1-P2: Optimize a portfolio.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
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
  		  	   		 		  		  		  		    	 		 		   		 		  
import numpy as np  		  	   		 		  		  		  		    	 		 		   		 		  
import matplotlib.pyplot as plt  		  	   		 		  		  		  		    	 		 		   		 		  
import pandas as pd  		  	   		 		  		  		  		    	 		 		   		 		  
from util import get_data, plot_data  		  	   		 		  		  		  		    	 		 		   		 		  

def author():
    return "mumakanth3"

def study_group():
    return "mumakanth3"

def testPolicy(symbol="AAPL", sd=dt.datetime(2010, 1, 1), ed=dt.datetime(2011,12,31), sv = 100000):
    Range = pd.date_range(sd,ed)
    data = get_data([symbol],Range,addSPY= False).dropna()
    trades = pd.DataFrame(0.0,index =data.index, columns= ["Shares"])
    shares = 0
    for i in range(len(data)-1):
        # We buy
        if(data[symbol].iloc[i] < data[symbol].iloc[i+1]):
            trades.loc[data.index[i],"Shares"] = (1000 - shares)
            shares = 1000

        #We Sell
        elif(data[symbol].iloc[i] > data[symbol].iloc[i+1]):
            trades.loc[data.index[i],"Shares"] = (-1000 - shares)
            shares = -1000
    return trades

def dailyReturns(trades,symbol="AAPL",sv= 100000):
    dailyreturns = pd.DataFrame(0.0,index= trades.index, columns = ['Normalized Returns'])
    shares = 0
    cash = sv
    data = get_data([symbol],trades.index,addSPY= False).dropna()
    for i in range(len(trades)):
            shares += trades.loc[trades.index[i],"Shares"]
            cash += trades.loc[trades.index[i],"Shares"]* data[symbol].iloc[i]*-1

            dailyreturns.loc[trades.index[i],"Normalized Returns"] = cash + shares *data[symbol].iloc[i]
    dailyreturns /= sv
    return dailyreturns

def baseline(trades,symbol = "AAPL"):
    Baseline = pd.DataFrame(0.0,index =trades.index, columns= ["Shares"])
    Baseline.loc[trades.index[0],"Shares"] = 1000
    return Baseline

# Credits page. I only used documentation and google searches to help me generate my code. FOr instance, I created a rough idea of how I wanted my tables, graphs, or function algorithms to be created. Then I would go into google and ask for help finding pandas libraries or plt library help to help implement my vision. At the most google would split out example help of how these packages and functions work with their own example. What I did was to help understand how those functions worked and then implemented them using my own ideas and methodologies. I did NOT Copy or ask for help creating code for me to use.




