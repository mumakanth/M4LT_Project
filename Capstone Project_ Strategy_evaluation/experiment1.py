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

def experiment(symbol = "JPM",in_sd = dt.datetime(2008, 1, 1),in_ed = dt.datetime(2009, 12, 31),out_sd = dt.datetime(2010, 1, 1),out_ed = dt.datetime(2011, 12, 31), sv = 100000,impact=.005,commission=9.95):
    manual = ms.ManualStrategy(False,impact,commission)
    strategy = sl.StrategyLearner(True,impact,commission)

    normalized_manual = manual.portfolio_calc(manual.testPolicy(symbol,out_sd,out_ed,sv),symbol,sv)
    normalized_baseline = manual.portfolio_calc(manual.baseline(symbol, out_sd, out_ed, sv),symbol, sv)
    normalized_manual = normalized_manual/normalized_manual.iloc[0]
    normalized_baseline = normalized_baseline/normalized_baseline.iloc[0]

    strategy.add_evidence(symbol,in_sd,in_ed,sv)
    normalized_strategy = strategy.portfolio_calc(strategy.testPolicy(symbol,out_sd,out_ed,sv),symbol,sv)
    normalized_strategy = normalized_strategy/normalized_strategy.iloc[0]
    plt.figure(figsize=(12, 6))
    plt.plot(normalized_manual, label = "Managed Strategy", color = "Red")
    plt.plot(normalized_baseline, label = "Bench Mark", color = "Purple")
    plt.plot(normalized_strategy, label = "Strategy Learner", color = "Blue")

    plt.xlabel("Dates")
    plt.ylabel("Normalized Value")
    plt.title("Managed Portfolio, Strategy Learner Portfolio and Bench Mark Comparison (Out-Of-Sample)")
    plt.legend()
    plt.savefig("experiment1_outsample.png", dpi = 300)
    plt.close()

    #In sample
    normalized_manual = manual.portfolio_calc(manual.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)
    normalized_baseline = manual.portfolio_calc(manual.baseline(symbol,in_sd,in_ed, sv),symbol, sv)
    normalized_manual = normalized_manual/normalized_manual.iloc[0]
    normalized_baseline = normalized_baseline/normalized_baseline.iloc[0]

    normalized_strategy = strategy.portfolio_calc(strategy.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)
    normalized_strategy = normalized_strategy/normalized_strategy.iloc[0]
    plt.figure(figsize=(12, 6))
    plt.plot(normalized_manual, label = "Managed Strategy", color = "Red")
    plt.plot(normalized_baseline, label = "Bench Mark", color = "Purple")
    plt.plot(normalized_strategy, label = "Strategy Learner", color = "Blue")

    plt.xlabel("Dates")
    plt.ylabel("Normalized Value")
    plt.title("Managed Portfolio, Strategy Learner Portfolio and Bench Mark Comparison (In-Sample)")
    plt.legend()
    plt.savefig("experiment1_insample.png", dpi = 300)
    plt.close()


