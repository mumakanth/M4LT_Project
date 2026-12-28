import numpy as np
import RTLearner as rt
from statistics import mode
class BagLearner(object):
    def __init__(self,learner, kwargs = {"argument1":1, "argument2":2}, bags = 20, boost = False, verbose = False):
        self.learner = learner
        self.kwargs = kwargs
        self.bags = bags
        self.boost = boost
        self.verbose = verbose

        learners = []
        for i in range(0,bags):
            learners.append(learner(**kwargs))
        self.learners = learners

        self.trained_learners = []

    def add_evidence(self,data_x,data_y):
        #Get row count.
        size = data_x.shape[0]
        for bag in self.learners:
            dataX = np.empty((0, data_x.shape[1]))
            dataY = np.array([])
            # Creating the training data x and y from the original data using this for loop
            for i in range(size):
                random_num = np.random.randint(size)
                dataX = np.vstack((dataX,data_x[random_num]))
                dataY = np.append(dataY,data_y[random_num])
            # Bag applies training data.
            self.trained_learners.append(bag.add_evidence(dataX,dataY))

    def author(self):
        return "mumakanth3"

    def query(self,points):
        #create an array to hold all of the output test y values that are collected from the bags in self learner.
        test_y = np.empty((0,points.shape[0]))
        for bag in self.learners:
          test_y = np.vstack((test_y,bag.query(points)))
        mode_t = np.array([])
        for i in test_y.T:
            mode_t = np.append(mode_t, mode(i))
        return mode_t

    def study_group(self):
        return "mumakanth3"

# Code credits
# So the code i used is all of mine. I did use certain methodologies from the lessons and teacher provided resources like the decision tree paper. I also when looking for ways to tackle problems like a random number generator or how to create a python class etc. Searched on the internet how to do that. I did NOT use the code as they provided, I just understood how they used those python functionalities and created my own.
