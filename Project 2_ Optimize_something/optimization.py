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
import scipy.optimize as spo
import matplotlib.pyplot as plt  		  	   		 		  		  		  		    	 		 		   		 		  
import pandas as pd  		  	   		 		  		  		  		    	 		 		   		 		  
from util import get_data, plot_data  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
# This is the function that will be tested by the autograder  		  	   		 		  		  		  		    	 		 		   		 		  
# The student must update this code to properly implement the functionality  		  	   		 		  		  		  		    	 		 		   		 		  

def author():
    return "mumakanth3"

def study_group():
    return "mumakanth3"

def optimize_portfolio(
    sd=dt.datetime(2008, 1, 1),
    ed=dt.datetime(2009, 1, 1),
    syms=["GOOG", "AAPL", "GLD", "XOM"],
    gen_plot=False,
):  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    This function should find the optimal allocations for a given set of stocks. You should optimize for maximum Sharpe  		  	   		 		  		  		  		    	 		 		   		 		  
    Ratio. The function should accept as input a list of symbols as well as start and end dates and return a list of  		  	   		 		  		  		  		    	 		 		   		 		  
    floats (as a one-dimensional numpy array) that represents the allocations to each of the equities. You can take  		  	   		 		  		  		  		    	 		 		   		 		  
    advantage of routines developed in the optional assess portfolio project to compute daily portfolio value and  		  	   		 		  		  		  		    	 		 		   		 		  
    statistics.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    :param sd: A datetime object that represents the start date, defaults to 1/1/2008  		  	   		 		  		  		  		    	 		 		   		 		  
    :type sd: datetime  		  	   		 		  		  		  		    	 		 		   		 		  
    :param ed: A datetime object that represents the end date, defaults to 1/1/2009  		  	   		 		  		  		  		    	 		 		   		 		  
    :type ed: datetime  		  	   		 		  		  		  		    	 		 		   		 		  
    :param syms: A list of symbols that make up the portfolio (note that your code should support any  		  	   		 		  		  		  		    	 		 		   		 		  
        symbol in the data directory)  		  	   		 		  		  		  		    	 		 		   		 		  
    :type syms: list  		  	   		 		  		  		  		    	 		 		   		 		  
    :param gen_plot: If True, optionally create a plot named plot.png. The autograder will always call your  		  	   		 		  		  		  		    	 		 		   		 		  
        code with gen_plot = False.  		  	   		 		  		  		  		    	 		 		   		 		  
    :type gen_plot: bool  		  	   		 		  		  		  		    	 		 		   		 		  
    :return: A tuple containing the portfolio allocations, cumulative return, average daily returns,  		  	   		 		  		  		  		    	 		 		   		 		  
        standard deviation of daily returns, and Sharpe ratio  		  	   		 		  		  		  		    	 		 		   		 		  
    :rtype: tuple  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    # Read in adjusted closing prices for given symbols, date range
    dates = pd.date_range(sd, ed)
    prices_all = get_data(syms, dates)  # automatically adds SPY
    prices = prices_all[syms]  # only portfolio symbols
    prices_SPY = prices_all["SPY"]  # only SPY, for comparison later

    # find the allocations for the optimal portfolio
    # note that the values here ARE NOT meant to be correct for a test case
    allocs = np.asarray(
        [0.2, 0.2, 0.3, 0.3]
    )  # add code here to find the allocations
    cr, adr, sddr, sr = [
        0.25,
        0.001,
        0.0005,
        2.1,
    ]  # add code here to compute stats

    # Setting alloc elements to 1/n
    allocs = np.full(len(syms), (1/len(syms)))
  	# Adding all values
    normalized = prices /prices.iloc[0]
    # When I wrote my code for assess. I didnt know we were already given the prices and instead manually sorted through csv thus my functions followed that format. In order to make the prices fit into my csv, I had to convert it to numpy and then flip the rows and columns to make it work.
    total = normalized.to_numpy().T


    # Using Optimizer to find optimal allocations.
    result = spo.minimize(analysis,allocs,args=(total),method = 'SLSQP',bounds = [(0.0,1.0)]*len(allocs),constraints =({'type':'eq','fun': lambda inputs: 1.0 -np.sum(inputs)}))
    allocs = result.x

    portVals,cr, adr, sddr, sr = calc(allocs,total)

    # Get daily portfolio value
    port_val = prices_SPY / prices_SPY.iloc[0] # add code here to compute daily portfolio values

    # Compare daily portfolio value with SPY using a normalized plot
    if gen_plot:
        # add code to plot here
        plt.plot(prices_SPY.index,portVals, label = "Optimized Portfolio")
        plt.plot(prices_SPY.index,port_val, label = "SPY")
        plt.xlabel("Dates")
        plt.ylabel("Normalized Value")
        plt.title("Optimized Portfolio Vs SPY")
        plt.legend()
        plt.savefig("Figure1.png", dpi = 300)
        plt.close()
        pass

    return allocs, cr, adr, sddr, sr

# Function used in minimize optimizer
def analysis(allocs,total):

    alloc = np.array(total)
    #Applies Allocations
    for i in range(len(allocs)):
        alloc[i] *= allocs[i]
    # Pos vals
    posVals = alloc

    #port vals.
    portVals = posVals.sum(axis=0)

    # Daily Returns
    dailyReturns = portVals.copy()
    dailyReturns[1:] = (portVals[1:]/portVals[:-1]) -1
    dailyReturns = dailyReturns[1:]

    # Necessary calculations.
    adr = dailyReturns.mean()
    sddr = dailyReturns.std(ddof=1)
    sr = adr /sddr * np.sqrt(252.0)

    return (sr*-1)

# Function is similar to optimizer analysis func but will return all of the required outputs for ideal alloc.
def calc(allocs,total):

    alloc = np.array(total)
    #Applies Allocations
    for i in range(len(allocs)):
        alloc[i] *= allocs[i]
    # Pos vals
    posVals = alloc
    #port vals.
    portVals = posVals.sum(axis=0)


    # Daily Returns
    dailyReturns = portVals.copy()
    dailyReturns[1:] = (portVals[1:]/portVals[:-1]) -1
    dailyReturns = dailyReturns[1:]

    #Normalizing
    portVals = portVals / portVals[0]

    # Necessary calculations.
    cr = (portVals[-1]/portVals[0])-1
    adr = dailyReturns.mean()
    sddr = dailyReturns.std(ddof=1)
    sr = adr /sddr * np.sqrt(252.0)

    return portVals,cr, adr, sddr, sr

def test_code():
    """
    This function WILL NOT be called by the auto grader.
    """

    start_date = dt.datetime(2009, 1, 1)
    end_date = dt.datetime(2010, 1, 1)
    symbols = ["GOOG", "AAPL", "GLD", "XOM", "IBM"]

    # Assess the portfolio
    allocations, cr, adr, sddr, sr = optimize_portfolio(
        sd=start_date, ed=end_date, syms=symbols, gen_plot=True
    )

    # Print statistics
    print(f"Start Date: {start_date}")
    print(f"End Date: {end_date}")
    print(f"Symbols: {symbols}")
    print(f"Allocations:{allocations}")
    print(f"Sharpe Ratio: {sr}")
    print(f"Volatility (stdev of daily returns): {sddr}")
    print(f"Average Daily Return: {adr}")
    print(f"Cumulative Return: {cr}")

if __name__ == "__main__":
    # This code WILL NOT be called by the auto grader
    # Do not assume that it will be called
    test_code()
    optimize_portfolio(
    sd=dt.datetime(2008, 6, 1),
    ed=dt.datetime(2009, 6, 1),
    syms=["IBM","X","GLD","JPM"],
    gen_plot=True)

# Code Citations.
# Some of the code I used came from the education lessons and the website provided in the canvas when it came to using bounds and constrains in minimize optimization. Other than that. THis is all my own work.
