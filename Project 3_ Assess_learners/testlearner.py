""""""  		  	   		 		  		  		  		    	 		 		   		 		  
"""  		  	   		 		  		  		  		    	 		 		   		 		  
Test a learner.  (c) 2015 Tucker Balch  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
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
"""  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import math  		  	   		 		  		  		  		    	 		 		   		 		  
import sys  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import numpy as np  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import LinRegLearner as lrl
import DTLearner as dt, BagLearner as bl, RTLearner as rt
import time
import matplotlib.pyplot as plt
  		  	   		 		  		  		  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		 		  		  		  		    	 		 		   		 		  
    if len(sys.argv) != 2:  		  	   		 		  		  		  		    	 		 		   		 		  
        print("Usage: python testlearner.py <filename>")  		  	   		 		  		  		  		    	 		 		   		 		  
        sys.exit(1)  		  	   		 		  		  		  		    	 		 		   		 		  
    inf = sys.argv[1]
    data = np.genfromtxt(inf,delimiter = ',')
    # compute how much of the data is training and testing
    data = data[1:,1:]
    cleaned_data = data.copy()


    ##################################################################
    #Experiment 1
    ##################################################################

    np.random.seed(903789338) #Random seed being my id.
    np.random.shuffle(cleaned_data) #Randomly shuffling the list contents after cleaning so we can take out the data.


    leaf_sizes = np.arange(1,51)
    in_sample = np.array([])
    out_sample = np.array([])
    train_rows = int(0.6 * cleaned_data.shape[0])
    test_rows = cleaned_data.shape[0] - train_rows
    for i in range(50):


        train_data_x = cleaned_data[:train_rows,:-1]
        train_data_y = cleaned_data[:train_rows,-1]

        test_data_x = cleaned_data[train_rows:, :-1]
        test_data_y = cleaned_data[train_rows:,-1]

        #Training DT
        dt_learner =dt.DTLearner(leaf_size = leaf_sizes[i],verbose = False)
        dt_learner.add_evidence(train_data_x,train_data_y)

        # Calculating and adding insample y values
        insamp_y = dt_learner.query(train_data_x)
        rmse = math.sqrt(((train_data_y - insamp_y) ** 2).sum() / train_data_y.shape[0])
        in_sample = np.append(in_sample,rmse)

        # Calculating and adding outsample y values
        outsamp_y = dt_learner.query(test_data_x)
        rmse_2 = math.sqrt(((test_data_y - outsamp_y) ** 2).sum() / test_data_y.shape[0])
        out_sample = np.append(out_sample,rmse_2)

    plt.figure()
    plt.plot(leaf_sizes, in_sample, label = "In Sample")
    plt.plot(leaf_sizes, out_sample, label = "Out Sample")
    plt.xlabel("Leaf Size")
    plt.ylabel("RMSE")
    plt.title("Experiment 1: DTLearner RMSE Vs Leaf Size Graph")
    plt.legend()
    plt.xlim(1, 50)
    plt.savefig(r"Experiment_1_DTLearner_RMSE_VS_Leaf_Size.png", dpi = 300)
    plt.close()

    ##################################################################
    #Figure 2
    ##################################################################

    np.random.shuffle(cleaned_data) #Randomly shuffling the list contents after cleaning so we can take out the data.

    train_rows = int(0.6 * cleaned_data.shape[0])

    test_rows = cleaned_data.shape[0] - train_rows
    leaf_sizes = np.arange(1,51)
    in_sample = np.array([])
    out_sample = np.array([])
    for i in range(50):

        train_data_x = cleaned_data[:train_rows,:-1]
        train_data_y = cleaned_data[:train_rows,-1]

        test_data_x = cleaned_data[train_rows:, :-1]
        test_data_y = cleaned_data[train_rows:,-1]

        bag_learner = bl.BagLearner(learner = dt.DTLearner,kwargs = {"leaf_size" : leaf_sizes[i]}, bags =20,boost = False,verbose = False)
        bag_learner.add_evidence(train_data_x,train_data_y)

        # Calculating and adding insample y values
        insamp_y = bag_learner.query(train_data_x)
        rmse = math.sqrt(((train_data_y - insamp_y) ** 2).sum() / train_data_y.shape[0])
        in_sample = np.append(in_sample,rmse)

        # Calculating and adding outsample y values
        outsamp_y = bag_learner.query(test_data_x)
        rmse_2 = math.sqrt(((test_data_y - outsamp_y) ** 2).sum() / test_data_y.shape[0])
        out_sample = np.append(out_sample,rmse_2)

    plt.figure()
    plt.plot(leaf_sizes, in_sample, label = "In Sample")
    plt.plot(leaf_sizes, out_sample, label = "Out Sample")
    plt.xlabel("Leaf Size")
    plt.ylabel("RMSE")
    plt.title("Experiment 2: BagLearner RMSE Vs Leaf Size Graph at 20 DT Learner Bags.")
    plt.legend()
    plt.xlim(1, 50)
    plt.savefig(r"Experiment_2_DTLearner_RMSE_VS_Leaf_Size_20_Bag.png", dpi = 300)
    plt.close()

    ##################################################################
    #Figure 3
    ##################################################################

    #Time Test
    np.random.shuffle(cleaned_data) #Randomly shuffling the list contents after cleaning so we can take out the data.


    leaf_sizes = np.arange(1,51)
    dt_time = np.array([])
    rt_time = np.array([])
    train_rows = int(0.6 * cleaned_data.shape[0])
    test_rows = cleaned_data.shape[0] - train_rows
    for i in range(50):


        train_data_x = cleaned_data[:train_rows,:-1]
        train_data_y = cleaned_data[:train_rows,-1]


        #Training DT
        dt_learner =dt.DTLearner(leaf_size = leaf_sizes[i],verbose = False)

        start_time = time.perf_counter()
        dt_learner.add_evidence(train_data_x,train_data_y)
        end_time = time.perf_counter()
        # Subtracting start from end time gives the total time it took to train the model.
        dt_time = np.append(dt_time,(end_time-start_time))

        #Training RT
        rt_learner =rt.RTLearner(leaf_size = leaf_sizes[i],verbose = False)

        start_time = time.perf_counter()
        rt_learner.add_evidence(train_data_x,train_data_y)
        end_time = time.perf_counter()
        # Subtracting start from end time gives the total time it took to train the model.
        rt_time = np.append(rt_time,(end_time-start_time))

    plt.figure()
    plt.plot(leaf_sizes, dt_time, label = "DT Time to Train")
    plt.plot(leaf_sizes, rt_time, label = "RT Time to Train")
    plt.xlabel("Leaf Size")
    plt.ylabel("Time (seconds)")
    plt.title("Experiment 3: DTLearner Vs RTLearner time to build over leaf size.")
    plt.legend()
    plt.xlim(1, 50)
    plt.savefig(r"Experiment_3_DTLearner_RTLearner_Time", dpi = 300)
    plt.close()


    np.random.shuffle(cleaned_data) #Randomly shuffling the list contents after cleaning so we can take out the data.


    leaf_sizes = np.arange(1,51)
    dt_mae = np.array([])
    rt_mae = np.array([])
    train_rows = int(0.6 * cleaned_data.shape[0])
    test_rows = cleaned_data.shape[0] - train_rows
    for i in range(50):


        train_data_x = cleaned_data[:train_rows,:-1]
        train_data_y = cleaned_data[:train_rows,-1]

        test_data_x = cleaned_data[train_rows:, :-1]
        test_data_y = cleaned_data[train_rows:,-1]

        #Training DT
        dt_learner =dt.DTLearner(leaf_size = leaf_sizes[i],verbose = False)
        dt_learner.add_evidence(train_data_x,train_data_y)

        #Training RT
        rt_learner =rt.RTLearner(leaf_size = leaf_sizes[i],verbose = False)
        rt_learner.add_evidence(train_data_x,train_data_y)

        # Calculating MAE

        dt_prediction = dt_learner.query(test_data_x)
        dt_mae =np.append(dt_mae,np.mean(np.abs(test_data_y-dt_prediction)))

        rt_prediction = rt_learner.query(test_data_x)
        rt_mae =np.append(rt_mae,np.mean(np.abs(test_data_y-rt_prediction)))
    plt.figure()
    plt.plot(leaf_sizes, dt_mae, label = "DT MAE")
    plt.plot(leaf_sizes, rt_mae, label = "RT MAE")
    plt.xlabel("Leaf Size")
    plt.ylabel("MAE")
    plt.title("Experiment 3: DTLearner VS RTLearner MAE over Leaf Sizes")
    plt.legend()
    plt.xlim(1, 50)
    plt.savefig(r"Experiment_3_DTLearner_RTLEARNER_MAE.png", dpi = 300)
    plt.close()

# Code credits
# So the code i used is all of mine. I did use certain methodologies from the lessons and teacher provided resources like the decision tree paper. I also when looking for ways to tackle problems like a random number generator or how to create a python class etc. Searched on the internet how to do that. I did NOT use the code as they provided, I just understood how they used those python functionalities and created my own.
