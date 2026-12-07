# Python script that calculates Shapley-Shubik power index values for 50 states + DC using randomly sampled permutations

# NECESSARY IMPORTS
import csv
import os
from math import comb
import numpy as np

# SETUP

# dictionary of each state and their number of electoral votes
electoral_votes = {
    "AL": 9, "AK": 3, "AZ": 11, "AR": 6, "CA": 54, "CO": 10, "CT": 7, "DE": 3,
    "DC": 3, "FL": 30, "GA": 16, "HI": 4, "ID": 4, "IL": 19, "IN": 11, "IA": 6,
    "KS": 6, "KY": 8, "LA": 8, "ME": 4, "MD": 10, "MA": 11, "MI": 15, "MN": 10,
    "MS": 6, "MO": 10, "MT": 4, "NE": 5, "NV": 6, "NH": 4, "NJ": 14, "NM": 5,
    "NY": 28, "NC": 16, "ND": 3, "OH": 17, "OK": 7, "OR": 8, "PA": 19, "RI": 4,
    "SC": 9, "SD": 3, "TN": 11, "TX": 40, "UT": 6, "VT": 3, "VA": 13, "WA": 12,
    "WV": 4, "WI": 10, "WY": 3,
}

# quota
quota = 270

# list of all states in order to create random permutations
states = list(electoral_votes)

# 1d array of weight of each state (electoral votes)
weight = np.array([electoral_votes[i] for i in states])

# n
n = 51

# function to randomly simulate 300,000 or specified # permutations, as it would be impossible to list all 51!
def ec_simulation(trials=300000):
    # initialize random number generator
    rng = np.random.default_rng()
    # array of zeros that will keep track of total pivots per state
    pivots = np.zeros(n, dtype=int)

    # for loop that runs for each trial
    for i in range(trials):
        # generates a random permutation of state voting order
        order = rng.permutation(n)
        # counts up the total of electoral votes cast based on this order
        totals = np.cumsum(weight[order])
        # looks into the array and finds the first element where the total is less than 270 and the next is greater
        first = np.searchsorted(totals, quota)
        # increments pivot list for the state that has the pivot in this trial
        pivots[order[first]] +=1
    # return the number of pivots each state had divided by the number of permutations for a % voting power value
    return pivots/trials




