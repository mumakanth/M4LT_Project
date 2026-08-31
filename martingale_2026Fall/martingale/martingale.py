""""""  		  	   		 		  		  		  		    	 		 		   		 		  
"""Assess a betting strategy.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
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
  		  	   		 		  		  		  		    	 		 		   		 		  
Student Name: Mahi Umakanth  	   		 		  		  		  		    	 		 		   		 		  
GT User ID: mumakanth3	  	   		 		  		  		  		    	 		 		   		 		  
GT ID: 903789338 		  	   		 		  		  		  		    	 		 		   		 		  
"""  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
import numpy as np  		  	   		 		  		  		  		    	 		 		   		 		  
import matplotlib.pyplot as plt 		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def author():  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    :return: The GT username of the student  		  	   		 		  		  		  		    	 		 		   		 		  
    :rtype: str  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    return "mumakanth3"   
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def gtid():  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    :return: The GT ID of the student  		  	   		 		  		  		  		    	 		 		   		 		  
    :rtype: int  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    return 903789338  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def get_spin_result(win_prob):  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    Given a win probability between 0 and 1, the function returns whether the probability will result in a win.  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
    :param win_prob: The probability of winning  		  	   		 		  		  		  		    	 		 		   		 		  
    :type win_prob: float  		  	   		 		  		  		  		    	 		 		   		 		  
    :return: The result of the spin.  		  	   		 		  		  		  		    	 		 		   		 		  
    :rtype: bool  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    result = False  		  	   		 		  		  		  		    	 		 		   		 		  
    if np.random.random() <= win_prob:  		  	   		 		  		  		  		    	 		 		   		 		  
        result = True  		  	   		 		  		  		  		    	 		 		   		 		  
    return result  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
  		  	   		 		  		  		  		    	 		 		   		 		  
def test_code():  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    Method to test your code  		  	   		 		  		  		  		    	 		 		   		 		  
    """  		  	   		 		  		  		  		    	 		 		   		 		  
    win_prob = 0.60  # set appropriately to the probability of a win  		  	   		 		  		  		  		    	 		 		   		 		  
    np.random.seed(gtid())  # do this only once  		  	   		 		  		  		  		    	 		 		   		 		  
    print(get_spin_result(win_prob))  # test the roulette spin  
    		  	   		 		  		  		  		    	 		 		   		 		  
    # add your code here to implement the experiments  		  	   		 		  		  		  		    	 		 		   		 		  
    experiment_1_part_1(win_prob)
    experiment_1_part_2(win_prob)  		  		

def experiment_1_part_1(win_prob):
    t = 0
    f = 0
    episodes =0
    
    plt.figure()
    x_axis = np.arange(1, 1001)
    
    while(episodes < 10):
        # Set the successive bet and episode winnings to 0 for the start of each episode.
        successive_bets = 0
        episode_winnings = 0
        
        #Set the bet amount to 1 at the start of each episode.
        bet_amount = 1

        y_axis = np.array([])
        
        # Loop runs till successive bets gets to 1000.
        while(successive_bets < 1000):
            
            # Loop runs when the winnings is less then 80.
            if(episode_winnings < 80):
                # If our bet wins we increase the episode winnings by the bet amount. If it loses then the winnings are reduced by the bet amount and the bet amount is doubled.
                if(get_spin_result(win_prob)):
                    episode_winnings += bet_amount
                    t += 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2
                    f += 1

            # Increase the successive bets by 1 after each bet. 
            successive_bets += 1
            
            # Add the data points into the array. 
            y_axis = np.append(y_axis, episode_winnings)
            
        # Increase the episodes by 1 after each episode.   
        episodes += 1    
        
        # Plotting each episode on the graph.
        plt.plot(x_axis, y_axis, label = "Episode: " + str(episodes))

    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("Number of Successive Bets")
    plt.ylabel("Total Episode Winnings")
    plt.title("Total Episode Wins vs Number of Successive Bets for 10 Episodes")
    plt.legend()
    plt.show()     		
    
def experiment_1_part_2(win_prob):
    episodes =0
    plt.figure()
    x_axis = np.arange(1, 1001)
    matrix = np.array([])
    while(episodes < 1000):
        # Set the successive bet and episode winnings to 0 for the start of each episode.
        successive_bets = 0
        episode_winnings = 0
        
        #Set the bet amount to 1 at the start of each episode.
        bet_amount = 1

        y_axis = np.array([])
        
        # Loop runs till successive bets gets to 1000.
        while(successive_bets < 1000):
            
            # Loop runs when the winnings is less then 80.
            if(episode_winnings < 80):
                # If our bet wins we increase the episode winnings by the bet amount. If it loses then the winnings are reduced by the bet amount and the bet amount is doubled.
                if(get_spin_result(win_prob)):
                    episode_winnings += bet_amount
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2

            # Increase the successive bets by 1 after each bet. 
            successive_bets += 1
            
            # Add the data points into the array. 
            y_axis = np.append(y_axis, episode_winnings)
            matrix = np.append(matrix, y_axis,axis =0)
        # Increase the episodes by 1 after each episode.   
        episodes += 1    
        print(matrix)
        

    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("")
    plt.ylabel("")
    plt.title("")
    plt.legend()
    plt.show()  		    	 		 		   		 		  
if __name__ == "__main__":  		  	   		 		  		  		  		    	 		 		   		 		  
    test_code()  		  	   		 		  		  		  		    	 		 		   		 		  
