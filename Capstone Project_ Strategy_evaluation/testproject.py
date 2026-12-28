import indicators as ind
import ManualStrategy as ms
import datetime as dt
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import experiment1 as e1
import experiment2 as e2
from util import get_data, plot_data

if __name__ == "__main__":
    manual = ms.ManualStrategy(False,0.005,9.95)
    manual.manual_plot(symbol="JPM",in_sd = dt.datetime(2008, 1, 1), in_ed = dt.datetime(2009, 12, 31),sv=100000)

    np.random.seed(903789338)

    e1.experiment(symbol = "JPM",in_sd = dt.datetime(2008, 1, 1),in_ed = dt.datetime(2009, 12, 31),out_sd = dt.datetime(2010, 1, 1),out_ed = dt.datetime(2011, 12, 31),sv=100000,impact=0.005, commission=9.95)

    e2.var_impact(symbol = "JPM",in_sd = dt.datetime(2008, 1, 1),in_ed = dt.datetime(2009, 12, 31), sv = 100000)


