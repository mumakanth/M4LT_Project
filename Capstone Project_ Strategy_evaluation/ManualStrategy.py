import indicators as ind
import datetime as dt
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from util import get_data, plot_data

class ManualStrategy():
    def __init__(self,verbose,impact,commission):
        self.verbose = verbose
        self.impact = impact
        self.commission = commission

    def add_evidence(self,symbol='IBM', sd=dt.datetime(2008, 1, 1, 0, 0), ed=dt.datetime(2009, 1, 1, 0, 0), sv=100000):
        pass


    def testPolicy(self,symbol = "JPM",sd = dt.datetime(2012, 1, 1),ed = dt.datetime(2012, 12, 31), sv = 100000):
        dates = pd.date_range(sd, ed)
        prices = get_data([symbol], dates, addSPY=False).dropna()

        bbo = ind.bollinger_bands(prices,window = 20)
        ppo = ind.ppo(prices)
        sma = ind.sma(prices,40)
        policy = []
        position = 0
        for i in range(len(sma)):
            if i < 40:
                if position == 0:
                    if bbo.iloc[i,0] <= .5 and ppo.iloc[i,0] > 0:
                        position = 1
                    elif bbo.iloc[i,0] >= .7 and ppo.iloc[i,0] <0:
                        position = -1
                elif position == 1:
                    if bbo.iloc[i,0] >= .5:
                        position = 0
                elif position == -1:
                    if bbo.iloc[i,0] <= .5:
                        position = 0
            else:
                if position == 0:
                    if prices.iloc[i,0] > sma.iloc[i,0] and bbo.iloc[i,0] <= .25 and ppo.iloc[i,0] > 0:
                        position = 1
                    elif prices.iloc[i,0] < sma.iloc[i,0] and bbo.iloc[i,0] >= .60 and ppo.iloc[i,0] < 0:
                        position = -1
                elif position == 1:
                    if bbo.iloc[i,0] >= 1.1:
                        position = 0
                elif position == -1:
                    if bbo.iloc[i,0] <= 0:
                        position = 0

            policy.append(position)

        trades = pd.DataFrame(self.share_conv(policy),index = prices.index,columns=[symbol])
        return trades

    def share_conv(self,policy):
        s = []
        shares = 0
        for i in range(len(policy)):
            s.append(policy[i]*1000 - shares)
            shares = policy[i] * 1000

        return s

    def baseline(self,symbol = "JPM",sd = dt.datetime(2012, 1, 1),ed = dt.datetime(2012, 12, 31), sv = 10000):
        dates = pd.date_range(sd, ed)
        prices = get_data([symbol], dates, addSPY=False).dropna()
        b = np.zeros(len(prices))
        b[0] = 1000
        base = pd.DataFrame(b, index = prices.index, columns = [symbol])
        return base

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

    def manual_plot(self, symbol="JPM", in_sd = dt.datetime(2008, 1, 1), in_ed = dt.datetime(2009, 12, 31), out_sd = dt.datetime(2010, 1, 1), out_ed = dt.datetime(2011, 12, 31), sv=100000):
        # In Sample
        normalized_manual = self.portfolio_calc(self.testPolicy(symbol,in_sd,in_ed,sv),symbol,sv)
        normalized_baseline = self.portfolio_calc(self.baseline(symbol, in_sd, in_ed, sv),symbol, sv)
        normalized_manual = normalized_manual/normalized_manual.iloc[0]
        normalized_baseline = normalized_baseline/normalized_baseline.iloc[0]

        holdings = self.testPolicy(symbol,in_sd,in_ed,sv)
        holdings = holdings[symbol].cumsum()

        plt.plot(normalized_manual, label = "Managed Strategy", color = "Red")
        plt.plot(normalized_baseline, label = "Bench Mark", color = "Purple")

        long_count = 0
        short_count = 0

        for i in range(len(holdings)):
            if holdings.iloc[i] == 1000 and (i== 0 or holdings.iloc[i-1] != 1000):
                plt.axvline(x=holdings.index[i],color="blue")
                long_count += 1
            elif holdings.iloc[i] == -1000 and (i== 0 or holdings.iloc[i-1] != -1000):
                plt.axvline(x=holdings.index[i],color="black")
                short_count += 1

        plt.plot([], [], color="blue", label=f"Long Entry ({long_count})")
        plt.plot([], [], color="black", label=f"Short Entry ({short_count})")
        plt.xlabel("Dates")
        plt.ylabel("Normalized Value")
        plt.title("Managed Portfolio Vs Bench Mark (In-Sample)")
        plt.legend()
        plt.savefig("manual_bench_in_sample.png", dpi = 300)
        plt.close()

        manual_ret = normalized_manual.pct_change().dropna()
        in_manual_cum = (normalized_manual.iloc[-1] - normalized_manual.iloc[0]) / normalized_manual.iloc[0] * 100
        in_manual_std = manual_ret.std()
        in_manual_mean = np.mean(manual_ret)

        base_ret = normalized_baseline.pct_change().dropna()
        in_bench_cum = (normalized_baseline.iloc[-1] - normalized_baseline.iloc[0]) / normalized_baseline.iloc[0] *100
        in_bench_std = base_ret.std()
        in_bench_mean = np.mean(base_ret)

        content = pd.DataFrame({"Strategy":["Manual","Baseline"],"Cumulative Return (%)":[f"{in_manual_cum:6f}",f"{in_bench_cum:6f}"],"Std":[f"{in_manual_std:6f}",f"{in_bench_std:6f}"],"Mean":[f"{in_manual_mean:6f}",f"{in_bench_mean:6f}"]})

        fig, ax = plt.subplots(figsize=(8, 2))
        ax.axis("off")

        table = ax.table(cellText = content.values,colLabels = content.columns,loc="center",cellLoc="center")
        table.set_fontsize(13)
        plt.title("Manual and Baseline Cumulative Return,Std,and Mean Table (In-Sample)")
        plt.savefig("manual_table_insample.png", dpi = 300)
        plt.close()

        #Out Sample
        normalized_manual = self.portfolio_calc(self.testPolicy(symbol,out_sd,out_ed,sv),symbol,sv)
        normalized_baseline = self.portfolio_calc(self.baseline(symbol,out_sd,out_ed,sv),symbol,sv)
        normalized_manual = normalized_manual/normalized_manual.iloc[0]
        normalized_baseline = normalized_baseline/normalized_baseline.iloc[0]

        holdings = self.testPolicy(symbol,out_sd,out_ed,sv)
        holdings = holdings[symbol].cumsum()

        plt.plot(normalized_manual, label = "Managed Strategy", color = "Red")
        plt.plot(normalized_baseline, label = "Bench Mark", color = "Purple")

        long_count = 0
        short_count = 0
        for i in range(len(holdings)):
            if holdings.iloc[i] == 1000 and (i== 0 or holdings.iloc[i-1] != 1000):
                plt.axvline(x=holdings.index[i],color="blue")
                long_count += 1
            elif holdings.iloc[i] == -1000 and (i== 0 or holdings.iloc[i-1] != -1000):
                plt.axvline(x=holdings.index[i],color="black")
                short_count += 1

        plt.plot([], [], color="blue", label=f"Long Entry ({long_count})")
        plt.plot([], [], color="black", label=f"Short Entry ({short_count})")

        plt.xlabel("Dates")
        plt.ylabel("Normalized Value")
        plt.title("Managed Portfolio Vs Bench Mark (Out-of-Sample)")
        plt.legend()
        plt.savefig("manual_bench_outsample.png", dpi = 300)
        plt.close()

        manual_ret = normalized_manual.pct_change().dropna()
        out_manual_cum = (normalized_manual.iloc[-1] - normalized_manual.iloc[0]) / normalized_manual.iloc[0] *100
        out_manual_std = manual_ret.std()
        out_manual_mean = np.mean(manual_ret)

        base_ret = normalized_baseline.pct_change().dropna()
        out_bench_cum = (normalized_baseline.iloc[-1] - normalized_baseline.iloc[0]) / normalized_baseline.iloc[0] *100
        out_bench_std = base_ret.std()
        out_bench_mean = np.mean(base_ret)

        content = pd.DataFrame({"Strategy":["Manual","Baseline"],"Cumulative Returns (%)":[f"{out_manual_cum:6f}",f"{out_bench_cum:6f}"],"Std": [f"{out_manual_std:6f}",f"{out_bench_std:6f}"],"Mean":[f"{out_manual_mean:6f}",f"{out_bench_mean:6f}"]})

        fig, ax = plt.subplots(figsize=(8, 2))
        ax.axis("off")

        table = ax.table(cellText = content.values,colLabels = content.columns,loc="center",cellLoc="center")
        table.set_fontsize(13)
        plt.title("Manual and Baseline Cumulative Return,Std,and Mean Table (Out-Of-Sample)")
        plt.savefig("manual_table_outsample.png", dpi = 300)
        plt.close()
    def author(self):
        return "mumakanth3"

    def study_group(self):
        return "mumakanth3"
