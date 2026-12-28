import numpy as np, LinRegLearner as lrl,BagLearner as bl
class InsaneLearner(object):
    def __init__(self,verbose = False):
        bag_learner = []
        for i in range(20):
            bag_learner.append(bl.BagLearner(learner = lrl.LinRegLearner,kwargs = {},bags = 20, verbose = False))
        self.bag_learner = bag_learner
    def add_evidence(self,data_x, data_y):
        for bag in self.bag_learner:
            bag.add_evidence(data_x,data_y)
    def author(self):
         return "mumakanth3"
    def query(self,points):
        total = np.array([])
        for bag in self.bag_learner:
            total = np.append(total,bag.query(points))
        return np.mean(total)
# Code credits
# So the code i used is all of mine. I did use certain methodologies from the lessons and teacher provided resources like the decision tree paper. I also when looking for ways to tackle problems like a random number generator or how to create a python class etc. Searched on the internet how to do that. I did NOT use the code as they provided, I just understood how they used those python functionalities and created my own.

