# Python script that calculates Shapley-Shubik power index values for 50 states + DC using randomly sampled permutations

# NECESSARY IMPORTS
import csv
import os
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

# SAMPLING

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
        # looks into the array and finds the first element where the total is greater than 270
        first = np.searchsorted(totals, quota)
        # increments pivot list for the state that has the pivot in this trial
        pivots[order[first]] +=1
    # return the number of pivots each state had divided by the number of permutations for a % voting power value
    return pivots/trials


# CALCULATE POWER PER CITIZEN
state_pop = {}
# get a dictionary with the population of each state
if os.path.exists("populations.csv"):
    with open("populations.csv") as f:
        for row in csv.DictReader(f):
            state_pop[row["state"]] = float(row["population"])

# tally total population from sum of all state populations
total_population = sum(state_pop.values())

# OUTPUT

# run a simulation
simulation = ec_simulation()
# empty dictionary for power values
power_per_state = {}
power_per_citizen = {}

# dictionary of every state and their power index
for i in range(0, len(states)):
    power_per_state[states[i]] = simulation[i]

# for loop that calculates power per citizen for every state
for i in range(0, len(states)):
    # this formula takes a states calculated power value and divides among state population, then multiplies by total population
    # which means that, supposedly, if every person in every state had equal power, each citizen would have 1.0 voting power
    power_per_citizen[states[i]] = (simulation[i]/list(state_pop.values())[i])*total_population

# put keys and values in lists
keys_list = list(power_per_citizen.keys())
values_list = list(power_per_citizen.values())

keys_list2 = list(power_per_state.keys())
values_list2 = list(power_per_state.values())

# formatted output, print state power index and citizen voting power scaled
print("STATE POWER INDEX")
for i in range(0, len(keys_list2)):
    print(f"{keys_list2[i]}: {values_list2[i]:.3f}")

print("\nCITIZEN VOTING POWER")
for i in range(0, len(keys_list)):
    print(f"{keys_list[i]}: {values_list[i]:.3f}")












