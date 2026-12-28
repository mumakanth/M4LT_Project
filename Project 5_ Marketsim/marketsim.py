""""""  		  	   		 		  		  		  		    	 		 		   		 		  
"""MC2-P1: Market simulator.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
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
  		  	   		 		  		  		  		    	 		 		   		 		  
Student Name: Mahi Umakanth (replace with your name)
GT User ID: mumakanth3 (replace with your User ID)
GT ID: 903789338 (replace with your GT ID)
"""  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import datetime as dt  		  	   		 		  		  		  		    	 		 		   		 		  
import os  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import numpy as np  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import pandas as pd  		  	   		 		  		  		  		    	 		 		   		 		  
from util import get_data, plot_data  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def compute_portvals(  		  	   		 		  		  		  		    	 		 		   		 		  
    orders_file="./orders/orders.csv",  		  	   		 		  		  		  		    	 		 		   		 		  
    start_val=1000000,  		  	   		 		  		  		  		    	 		 		   		 		  
    commission=9.95,  		  	   		 		  		  		  		    	 		 		   		 		  
    impact=0.005,  		  	   		 		  		  		  		    	 		 		   		 		  
):  		  	   		 		  		  		  		    	 		 		   		 		  
    """
    Computes the portfolio values.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    :param orders_file: Path of the order file or the file object  		  	   		 		  		  		  		    	 		 		   		 		  
    :type orders_file: str or file object  		  	   		 		  		  		  		    	 		 		   		 		  
    :param start_val: The starting value of the portfolio  		  	   		 		  		  		  		    	 		 		   		 		  
    :type start_val: int  		  	   		 		  		  		  		    	 		 		   		 		  
    :param commission: The fixed amount in dollars charged for each transaction (both entry and exit)  		  	   		 		  		  		  		    	 		 		   		 		  
    :type commission: float  		  	   		 		  		  		  		    	 		 		   		 		  
    :param impact: The amount the price moves against the trader compared to the historical data at each transaction  		  	   		 		  		  		  		    	 		 		   		 		  
    :type impact: float  		  	   		 		  		  		  		    	 		 		   		 		  
    :return: the result (portvals) as a single-column dataframe, containing the value of the portfolio for each trading day in the first column from start_date to end_date, inclusive.  		  	   		 		  		  		  		    	 		 		   		 		  
    :rtype: pandas.DataFrame  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    # this is the function the autograder will call to test your code  		  	   		 		  		  		  		    	 		 		   		 		  
    # NOTE: orders_file may be a string, or it may be a file object. Your  		  	   		 		  		  		  		    	 		 		   		 		  
    # code should work correctly with either input  		  	   		 		  		  		  		    	 		 		   		 		  
    # TODO: Your code here  		  	   		 		  		  		  		    	 		 		   		 		  

    #Here we are importing and cleaning the orders data file into a pandas array.
    orders_df = pd.read_csv(orders_file, index_col='Date', parse_dates=True, na_values=['nan'])
    orders_df.sort_index()


    # Here we are getting start and end date using the array above.
    start_date = orders_df.index[0]
    end_date = orders_df.index[-1]

    # Storing the unique symbols in this array for use later.
    symbol = orders_df['Symbol'].unique()



    # Prices will track all of the adjusted stock prices for all of our unique stocks in the range.
    prices = get_data(symbol, pd.date_range(start_date, end_date))

    # Makes sure that we are trading on only valid days.
    cleaned_dates = prices.index
    # This data frame tracks the stock amount changes of each unique stock and cash per day
    allocations = np.append(symbol, 'Cash')
    trades = pd.DataFrame(0,index = cleaned_dates, columns= allocations)
    # Now we will traverse and track when a stock is bought or sold along with a calculation for impact and comisison
    for date,row in orders_df.iterrows():
        if row['Order'] == 'BUY':
            # If we buy, then we increment that symbols share by the amount in csv. We also lower the cash value by the amount of shares we bought x current price x the impact value and take into account loss in comission
            trades.at[date,row['Symbol']] += row['Shares']
            trades.at[date, 'Cash'] -= row['Shares'] * prices.at[date,row['Symbol']] *(impact + 1) + commission
        else:
            # Opposite yet same logic for sell.
            trades.at[date,row['Symbol']] -= row['Shares']
            trades.at[date, 'Cash'] += row['Shares'] * prices.at[date,row['Symbol']]* (1-impact) - commission

    cash = start_val

    # Calculating daily portfolio allocs in dollars by using this python function i found in documentation which will allow me to keep track of the values per day. We then add the start value to each day as it doesnt change every day.
    port_allocs = trades.cumsum()
    # Adding cash gives our cash balance per day
    port_allocs['Cash'] += start_val

    # Create data frame of port vals that has the dates and columns containing port values.
    portvals = pd.DataFrame(0,index = cleaned_dates, columns = ['Portfolio Value'])
    # Here we traverse through the days and add upp all of the values in the row from previous array.
    for date,row in port_allocs.iterrows():
        total = row['Cash']
        # helps to add up each stock by traversing through symbol list established earlier.
        for s in symbol:
            total += port_allocs.at[date,s] * prices.at[date,s]
        portvals.at[date,'Portfolio Value'] = total
    print(portvals)

    rv = pd.DataFrame(index=portvals.index, data=portvals.values)  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    return rv  		  	   		 		  		  		  		    	 		 		   		 		  
    return portvals  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def test_code():  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    Helper function to test code  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    # this is a helper function you can use to test your code  		  	   		 		  		  		  		    	 		 		   		 		  
    # note that during autograding his function will not be called.  		  	   		 		  		  		  		    	 		 		   		 		  
    # Define input parameters  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    of = "./orders/orders-02.csv"
    sv = 1000000  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    # Process orders  		  	   		 		  		  		  		    	 		 		   		 		  
    portvals = compute_portvals(orders_file=of, start_val=sv)  		  	   		 		  		  		  		    	 		 		   		 		  
    if isinstance(portvals, pd.DataFrame):  		  	   		 		  		  		  		    	 		 		   		 		  
        portvals = portvals[portvals.columns[0]]  # just get the first column  		  	   		 		  		  		  		    	 		 		   		 		  
    else:  		  	   		 		  		  		  		    	 		 		   		 		  
        "warning, code did not return a DataFrame"  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    # Get portfolio stats  		  	   		 		  		  		  		    	 		 		   		 		  
    # Here we just fake the data. you should use your code from previous assignments.  		  	   		 		  		  		  		    	 		 		   		 		  
    start_date = dt.datetime(2008, 1, 1)  		  	   		 		  		  		  		    	 		 		   		 		  
    end_date = dt.datetime(2008, 6, 1)  		  	   		 		  		  		  		    	 		 		   		 		  
    cum_ret, avg_daily_ret, std_daily_ret, sharpe_ratio = [  		  	   		 		  		  		  		    	 		 		   		 		  
        0.2,  		  	   		 		  		  		  		    	 		 		   		 		  
        0.01,  		  	   		 		  		  		  		    	 		 		   		 		  
        0.02,  		  	   		 		  		  		  		    	 		 		   		 		  
        1.5,  		  	   		 		  		  		  		    	 		 		   		 		  
    ]  		  	   		 		  		  		  		    	 		 		   		 		  
    cum_ret_SPY, avg_daily_ret_SPY, std_daily_ret_SPY, sharpe_ratio_SPY = [  		  	   		 		  		  		  		    	 		 		   		 		  
        0.2,  		  	   		 		  		  		  		    	 		 		   		 		  
        0.01,  		  	   		 		  		  		  		    	 		 		   		 		  
        0.02,  		  	   		 		  		  		  		    	 		 		   		 		  
        1.5,  		  	   		 		  		  		  		    	 		 		   		 		  
    ]  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    # Compare portfolio against $SPX  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Date Range: {start_date} to {end_date}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print()  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Sharpe Ratio of Fund: {sharpe_ratio}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Sharpe Ratio of SPY : {sharpe_ratio_SPY}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print()  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Cumulative Return of Fund: {cum_ret}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Cumulative Return of SPY : {cum_ret_SPY}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print()  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Standard Deviation of Fund: {std_daily_ret}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Standard Deviation of SPY : {std_daily_ret_SPY}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print()  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Average Daily Return of Fund: {avg_daily_ret}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Average Daily Return of SPY : {avg_daily_ret_SPY}")  		  	   		 		  		  		  		    	 		 		   		 		  
    print()  		  	   		 		  		  		  		    	 		 		   		 		  
    print(f"Final Portfolio Value: {portvals[-1]}")  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		 		  		  		  		    	 		 		   		 		  
    test_code()  		  	   		 		  		  		  		    	 		 		   		 		  

def author():
    return "mumakanth3"

def study_group():
    return "mumakanth3"

# For this lesson, all I used was google and basic documentation. I also got algorithmic help via google searching especially with thec cumalitvie function. The way google searches were used was I asked it "Are there any python function that can do x, y, and z". The searches would spit out documentation or examples of python's features which I used to learn and applied it in my own unique context and situation.
