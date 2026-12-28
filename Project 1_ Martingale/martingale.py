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
    win_prob = 0.4737  # set appropriately to the probability of a win
    np.random.seed(gtid())  # do this only once

    # add your code here to implement the experiments
    experiment_2_part_1(win_prob)
    experiment_2_part_2(win_prob)
    experiment_1_part_1(win_prob)
    experiment_1_part_2(win_prob)
    experiment_1_part_3(win_prob)




def experiment_1_part_1(win_prob):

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
                    bet_amount = 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2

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
    plt.savefig(r"images/experiment_1_part_1.png", dpi = 300)
    plt.close()



def experiment_1_part_2(win_prob):
    episodes = 0
    plt.figure()
    x_axis = np.arange(1, 1001)
    matrix = []
    count = 0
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
                    bet_amount = 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2

            # Increase the successive bets by 1 after each bet.
            successive_bets += 1

            # Add the data points into the array.
            y_axis = np.append(y_axis, episode_winnings)

        # Append the completed episode's data to matrix.
        matrix.append(y_axis)
        # Increase the episodes by 1 after each episode.
        episodes += 1

    # Need to convert for this to work.
    matrix = np.array(matrix)
    # Getting an array of the means at each successive bet for all the episodes.
    mean = np.mean(matrix, axis = 0)
    # Getting an array of the standard deviations at each successive bet for all the episodes.
    std = np.std(matrix, axis = 0)

    # Getting the mean + std and mean - std for plotting.
    mean_plus_std = mean + std
    mean_minus_std = mean - std

    # Plotting the mean, mean + std and mean - std on the graph.
    plt.plot(x_axis, mean, label = "Mean of 1000 Episodes")
    plt.plot(x_axis, mean_plus_std, label = "Mean + Standard Deviation")
    plt.plot(x_axis, mean_minus_std, label = "Mean - Standard Deviation")
    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("Number of Successive Bets")
    plt.ylabel("Total Episode Winnings")
    plt.title("Mean and Standard Deviation of 1000 Episodes For Experiment 1")
    plt.legend()
    plt.savefig(r"images/experiment_1_part_2.png", dpi = 300)
    plt.close()

    # Creating a table for data analysis.
    plt.figure()
    table_values = [
    [x_axis[0],mean[0],std[0]],
    [x_axis[9],mean[9],std[9]],
    [x_axis[24],mean[24],std[24]],
    [x_axis[49],mean[49],std[49]],
    [x_axis[99],mean[99],std[99]],
    [x_axis[149],mean[149],std[149]],
    [x_axis[199],mean[199],std[199]],
    [x_axis[249],mean[249],std[249]],
    [x_axis[499],mean[499],std[499]],
    [x_axis[749],mean[749],std[749]],
    [x_axis[996],mean[996],std[996]],
    [x_axis[997],mean[997],std[997]],
    [x_axis[998],mean[998],std[998]],
    [x_axis[999],mean[999],std[999]]
    ]
    plt.table(
    cellText = table_values,
    colLabels =["Spin Number","Mean","Standard Deviation"],
    loc = "center"
    )
    plt.title("Mean and Standard Deviation Table For Experiment 1")
    plt.axis("off")
    plt.savefig(r"images/experiment_1_part_2_table_analysis.png", dpi = 300)
    plt.close()
def experiment_1_part_3(win_prob):
    episodes = 0
    plt.figure()
    x_axis = np.arange(1, 1001)
    matrix = []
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
                    bet_amount = 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2

            # Increase the successive bets by 1 after each bet.
            successive_bets += 1

            # Add the data points into the array.
            y_axis = np.append(y_axis, episode_winnings)

        # Append the completed episode's data to matrix.
        matrix.append(y_axis)
        # Increase the episodes by 1 after each episode.
        episodes += 1

    # Need to convert for this to work.
    matrix = np.array(matrix)
    # Getting an array of the median at each successive bet for all the episodes.
    median = np.median(matrix, axis = 0)
    # Getting an array of the standard deviations at each successive bet for all the episodes.
    std = np.std(matrix, axis = 0)

    # Getting the median + std and mean - std for plotting.
    median_plus_std = median + std
    median_minus_std = median - std

    # Plotting the mean, mean + std and mean - std on the graph.
    plt.plot(x_axis, median, label = "Median of 1000 Episodes")
    plt.plot(x_axis, median_plus_std, label = "Median + Standard Deviation")
    plt.plot(x_axis, median_minus_std, label = "Median - Standard Deviation")
    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("Number of Successive Bets")
    plt.ylabel("Total Episode Winnings")
    plt.title("Median and Standard Deviation of 1000 Episodes For Experiment 1")
    plt.legend()
    plt.savefig(r"images/experiment_1_part_3.png", dpi = 300)
    plt.close()

def experiment_2_part_1(win_prob):
    episodes = 0
    plt.figure()
    x_axis = np.arange(1, 1001)
    matrix = []
    while(episodes < 1000):
        # Set the successive bet and episode winnings to 0 for the start of each episode.
        successive_bets = 0
        episode_winnings = 0

        #Set the bet amount to 1 at the start of each episode.
        bet_amount = 1

        y_axis = np.array([])

        # Loop runs till successive bets gets to 1000.
        while(successive_bets < 1000):

            # Loop runs when the winnings is less then or equal to -256.
            if(episode_winnings <= -256):
                episode_winnings = -256
            # Loop runs when the winnings is less then 80.
            elif(episode_winnings < 80):

                # Checks to see if the bet amount is greater than the absolute value of -256 minus the episode winnings. If it is then the bet amount is set to the absolute value of -256 minus the episode winnings.
                if(bet_amount > abs(-256-episode_winnings)):
                    bet_amount = abs(-256-episode_winnings)

                # If our bet wins we increase the episode winnings by the bet amount. If it loses then the winnings are reduced by the bet amount and the bet amount is doubled.
                if(get_spin_result(win_prob)):
                    episode_winnings += bet_amount
                    bet_amount = 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2


            # Increase the successive bets by 1 after each bet.
            successive_bets += 1

            # Add the data points into the array.
            y_axis = np.append(y_axis, episode_winnings)

        # Append the completed episode's data to matrix.
        matrix.append(y_axis)
        # Increase the episodes by 1 after each episode.
        episodes += 1

    # Need to convert for this to work.
    matrix = np.array(matrix)
    # Getting an array of the means at each successive bet for all the episodes.
    mean = np.mean(matrix, axis = 0)
    # Getting an array of the standard deviations at each successive bet for all the episodes.
    std = np.std(matrix, axis = 0)

    # Getting the mean + std and mean - std for plotting.
    mean_plus_std = mean + std
    mean_minus_std = mean - std

    # Plotting the mean, mean + std and mean - std on the graph.
    plt.plot(x_axis, mean, label = "Mean of 1000 Episodes")
    plt.plot(x_axis, mean_plus_std, label = "Mean + Standard Deviation")
    plt.plot(x_axis, mean_minus_std, label = "Mean - Standard Deviation")
    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("Number of Successive Bets")
    plt.ylabel("Total Episode Winnings")
    plt.title("Mean and Standard Deviation of 1000 Episodes For Experiment 2")
    plt.legend()
    plt.savefig(r"images/experiment_2_part_1.png", dpi = 300)
    plt.close()

    # Creating a table for data analysis.
    plt.figure()
    table_values = [
    [x_axis[0],mean[0],std[0]],
    [x_axis[9],mean[9],std[9]],
    [x_axis[24],mean[24],std[24]],
    [x_axis[49],mean[49],std[49]],
    [x_axis[99],mean[99],std[99]],
    [x_axis[149],mean[149],std[149]],
    [x_axis[199],mean[199],std[199]],
    [x_axis[249],mean[249],std[249]],
    [x_axis[499],mean[499],std[499]],
    [x_axis[749],mean[749],std[749]],
    [x_axis[996],mean[996],std[996]],
    [x_axis[997],mean[997],std[997]],
    [x_axis[998],mean[998],std[998]],
    [x_axis[999],mean[999],std[999]]
    ]
    plt.table(
    cellText = table_values,
    colLabels =["Spin Number","Mean","Standard Deviation"],
    loc = "center"
    )
    plt.title("Mean and Standard Deviation Table For Experiment 2")
    plt.axis("off")
    plt.savefig(r"images/experiment_2_part_1_mean_stdev_table_analysis.png", dpi = 300)
    plt.close()

    # Creating an array of the final winnings at the 1000th spin of each episode
    end_spins = [x[999] for x in matrix]
    end_spins = np.array(end_spins)
    unique, values = np.unique(end_spins, return_counts = "true")
    plt.figure()
    table_values =[
    [unique[0], values[0]],
    [unique[1], values[1]]
    ]
    plt.table(
    cellText = table_values,
    colLabels =["Episode Winning Amount","Number of Occurances"],
    loc = "center"
    )
    plt.axis("off")
    plt.title("Unique Winnings and Their Occurance in Experiment 2")
    plt.savefig(r"images/experiment_2_part_1_winnings_table_analysis.png", dpi = 300)
    plt.close()
def experiment_2_part_2(win_prob):
    episodes = 0
    plt.figure()
    x_axis = np.arange(1, 1001)
    matrix = []
    while(episodes < 1000):
        # Set the successive bet and episode winnings to 0 for the start of each episode.
        successive_bets = 0
        episode_winnings = 0

        #Set the bet amount to 1 at the start of each episode.
        bet_amount = 1

        y_axis = np.array([])

        # Loop runs till successive bets gets to 1000.
        while(successive_bets < 1000):

            # Loop runs when the winnings is less then or equal to -256.
            if(episode_winnings <= -256):
                episode_winnings = -256

            # Loop runs when the winnings is less then 80.
            elif(episode_winnings < 80):

                # Checks to see if the bet amount is greater than the absolute value of -256 minus the episode winnings. If it is then the bet amount is set to the absolute value of -256 minus the episode winnings.
                if(bet_amount > abs(-256-episode_winnings)):
                    bet_amount = abs(-256-episode_winnings)

                # If our bet wins we increase the episode winnings by the bet amount. If it loses then the winnings are reduced by the bet amount and the bet amount is doubled.
                if(get_spin_result(win_prob)):
                    episode_winnings += bet_amount
                    bet_amount = 1
                else:
                    episode_winnings -= bet_amount
                    bet_amount *= 2


            # Increase the successive bets by 1 after each bet.
            successive_bets += 1

            # Add the data points into the array.
            y_axis = np.append(y_axis, episode_winnings)

        # Append the completed episode's data to matrix.
        matrix.append(y_axis)
        # Increase the episodes by 1 after each episode.
        episodes += 1

    # Need to convert for this to work.
    matrix = np.array(matrix)
    # Getting an array of the means at each successive bet for all the episodes.
    median = np.median(matrix, axis = 0)
    # Getting an array of the standard deviations at each successive bet for all the episodes.
    std = np.std(matrix, axis = 0)

    # Getting the mean + std and mean - std for plotting.
    median_plus_std = median + std
    median_minus_std = median - std

    # Plotting the mean, mean + std and mean - std on the graph.
    plt.plot(x_axis, median, label = "Median of 1000 Episodes")
    plt.plot(x_axis, median_plus_std, label = "Median + Standard Deviation")
    plt.plot(x_axis, median_minus_std, label = "Median - Standard Deviation")
    # Setting Axis labels and limits for the graph.
    plt.xlim(0,300)
    plt.ylim(-256,100)
    plt.xlabel("Number of Successive Bets")
    plt.ylabel("Total Episode Winnings")
    plt.title("Median and Standard Deviation of 1000 Episodes For Experiment 2")
    plt.legend()
    plt.savefig(r"images/experiment_2_part_2.png", dpi = 300)
    plt.close()

if __name__ == "__main__":
    test_code()
