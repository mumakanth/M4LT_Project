import numpy as np

class DTLearner(object):
    def __init__(self, leaf_size =1, verbose=False):
        self.leaf_size = leaf_size
        self.tree = None


    def build_tree(self,data_x,data_y):
        #Initial condition being that the row size is equal to or less than leaf size or if all of the y values in set are equal to each other.
        if (data_x.shape[0] <= self.leaf_size or (np.unique(data_y)).size == 1):
            # -1 means a leaf
            return np.array([[-1,np.mean(data_y), np.nan, np.nan]])

        # This is to establish an array to place the coeff for each feature.
        feature_coeff = []
        for i in range (data_x.shape[1]):
            correlation = abs(np.corrcoef(data_x[:,i],data_y)[0,1])
            feature_coeff.append(correlation)

        # Find the biggest coeff and then use another function to find which index its at which determines the best coeff.
        highest_coeff = max(feature_coeff)
        best_feature = feature_coeff.index(highest_coeff)

        # Creating Split Val
        split_val = np.median(data_x[:,best_feature])

        #left and right side tree
        left = data_x[:,best_feature] <= split_val
        right = data_x[:,best_feature] > split_val

        # With testing, we found that there needs to be a case to check if either of the sides had no values within to stop an infinite loop.
        if not np.any(left) or not np.any(right):
            return np.array([[-1,np.mean(data_y), np.nan, np.nan]])

        left_tree = self.build_tree(data_x[left],data_y[left])
        right_tree = self.build_tree(data_x[right],data_y[right])

        root = np.array([best_feature,split_val,1, (left_tree.shape[0]+1)])
        return np.vstack((root,left_tree,right_tree))

    def add_evidence(self,data_x,data_y):
            self.tree = self.build_tree(data_x,data_y)

    def query(self,points):
        test_y = np.array([])
        for point in points:
            test_y = np.append(test_y,self.traverse_tree(point,0))
        return test_y

    def traverse_tree(self,point,location):
        feature,split_val,left,right = self.tree[location,:]

        if feature == -1 : #aka we are at a leaf
            return split_val

        if point[int(feature)] <= split_val:
            return self.traverse_tree(point,int(location+left))
        else:
            return self.traverse_tree(point,int(location+right))

    def author(self):
        return "mumakanth3"

    def study_group(self):
        return "mumakanth3"

# Code credits
# So the code i used is all of mine. I did use certain methodologies from the lessons and teacher provided resources like the decision tree paper. I also when looking for ways to tackle problems like a random number generator or how to create a python class etc. Searched on the internet how to do that. I did NOT use the code as they provided, I just understood how they used those python functionalities and created my own.

