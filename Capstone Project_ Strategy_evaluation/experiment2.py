import indicators as ind
import ManualStrategy as ms
import BagLearner as bl
import RTLearner as rt
import StrategyLearner as sl
import datetime as dt
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from util import get_data, plot_data

def var_impact(symbol = "JPM",in_sd = dt.datetime(2012, 1, 1),in_ed = dt.datetime(2012, 12, 31), sv = 100000):
    strategy_low = sl.StrategyLearner(False,.005,0)
    strategy_none = sl.StrategyLearner(False,0,0)
    strategy_high = sl.StrategyLearner(False,.03,0)

    strategy_low.add_evidence(symbol,in_sd,in_ed,sv)
    strategy_none.add_evidence(symbol,in_sd,in_ed,sv)
    strategy_high.add_evidence(symbol,in_sd,in_ed,sv)

    normalized_strategy_low = strategy_low.portfolio_calc(strategy_low.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)
    normalized_strategy_none = strategy_none.portfolio_calc(strategy_none.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)
    normalized_strategy_high = strategy_high.portfolio_calc(strategy_high.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)

    normalized_strategy_low = normalized_strategy_low/normalized_strategy_low.iloc[0]
    normalized_strategy_none = normalized_strategy_none/normalized_strategy_none.iloc[0]
    normalized_strategy_high = normalized_strategy_high/normalized_strategy_high.iloc[0]

    plt.plot(normalized_strategy_none, label = "No Impact (0)", color = "Purple")
    plt.plot(normalized_strategy_low, label = " Low Impact (.005)", color = "Red")
    plt.plot(normalized_strategy_high, label = "High Impact (.03)", color = "Blue")

    plt.xlabel("Dates")
    plt.ylabel("Normalized Value")
    plt.title("Strategy Learner for Different Impacts (In-Sample)")
    plt.legend()
    plt.savefig("experiment2_graph.png", dpi = 300)
    plt.close()

    cumulative_none = (normalized_strategy_none.iloc[-1] - normalized_strategy_none.iloc[0])/normalized_strategy_none.iloc[0] *100
    cumulative_low = (normalized_strategy_low.iloc[-1] - normalized_strategy_low.iloc[0])/normalized_strategy_low[0] * 100
    cumulative_high = (normalized_strategy_high.iloc[-1] - normalized_strategy_high.iloc[0])/normalized_strategy_high[0] * 100

    trade_none = strategy_none.trade_amount
    trade_low = strategy_low.trade_amount
    trade_high = strategy_high.trade_amount
    content = pd.DataFrame({"Impact":["None: 0","Low: 0.005","High: 0.03"],"Cumulative Returns":[f"{cumulative_none:6f}",f"{cumulative_low:6f}",f"{cumulative_high:6f}"],"Number of Trades":[trade_none,trade_low,trade_high]})

    fig, ax = plt.subplots(figsize=(8, 2))
    ax.axis("off")

    table = ax.table(cellText = content.values,colLabels = content.columns,loc="center",cellLoc="center")
    table.set_fontsize(11)
    plt.title("Experiment 2: Strategy Learner Impact Value's Effect on Cumulative Return and Trade Amounts")
    plt.savefig("experiment2_table.png", dpi = 300)
    plt.close()
