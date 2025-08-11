# american call option binary tree of 50/100/150/200 banks
# spot = 95, strike = 100, dte = 1M(1/12), sigma = 0.5, rf = 0.1 (discrete compounding)

import pandas as pd
import numpy as np
import warnings

#parameters -- change appropriately
spot = 95
strike = 100
dte = 1/12
sigma = 0.5
rf = 0.1
n = 200

#builds a binomial tree
def binomialTree(spot, strike, dte, sigma, rf, n):

    tree = [[spot]] # the final binary tree with the outer index being the step 
                    #i in {0,1,...,n} and the inner is the position withing the timestep from bottom to top.

    delta = (dte)/n
    print(f"Your delta(t) for {n} timesteps is -> {delta}")
    riskFree = 1+delta*rf
    print(f"Your risk free (discrete) rate is -> {riskFree}")
    u = np.exp(sigma*np.sqrt(delta)) #conventional multiplier for CRR pricing model
    print(f"Your upstate multiplier is -> {u}")
    v = 1/u #comes from 1-u or esle explicitly with -sigma 
    print(f"Your downstate multiplier is -> {v}")
    p = (riskFree-(v)) / (u-v) #the risk neutral probability of upmove aka ratio of interest and mulitplier
    print(f"Your probability is -> {p}\n")

    if p<0 or p>1:
        warnings.warn("Something is wrong -- probability is out of bound.")

    for i in range(1, n+1):
        bank = []
        for j in range (i+1): #mistakenlgy first did 2^i forgetting that different paths can led to the same node
            node = spot*(u**j)*(v**(i-j)) #number of upmoves times number of downmoves
            bank.append(node)
        tree.append(bank)
        
    return tree, riskFree, p

tree, riskFree, p = binomialTree(spot, strike, dte, sigma, rf, n)


def valuation(tree, riskFree, p, strike, n):

    valueTree = [[] for _ in range(n+1)] #creates list of lists of size n+1
    finalBank = []

    #computes the payoff at expiry bank
    for node in tree[-1]:
        payoff = max((node-strike),0)
        finalBank.append(payoff)
    valueTree[-1] = finalBank

    #build the value tree
    for i in range(len(valueTree)-2, -1, -1): #going backwards down the binary tree
        valueBank = []
        for j in range(i+1): #iterating over each node
            value = max(((p*valueTree[i+1][j+1])+((1-p)*(valueTree[i+1][j])))/riskFree,tree[i][j]-strike) #note: riskFree is the discounting factor not the actual rf rate
            valueBank.append(value)
        valueTree[i] = valueBank
    
    return print(valueTree[0][0])

valuation(tree, riskFree, p, strike, n)