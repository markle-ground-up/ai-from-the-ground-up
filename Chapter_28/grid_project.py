# SPDX-License-Identifier: MIT
## @file grid_project.py
# @brief AI from the Ground Up - Chapter 28.
# @author Brian A. Markle
# @date 30 December 2026
# @copyright Copyright (c) 2026 Brian A. Markle. Released under the MIT License (see LICENSE).
# @note Original and author-adapted companion project code.
# @note Developed and adapted for the book with AI assistance.
# @note Project attribution; preserve third-party credits and licenses.
# @note See AUTHORS.md and THIRD_PARTY_NOTICES.md.

"""Q-learning in a deterministic 4x4 educational grid."""
import numpy as np
from pathlib import Path
HERE=Path(__file__).resolve().parent
START=0;GOAL=15;WALLS={5,9};MOVES=[(-1,0),(0,1),(1,0),(0,-1)]
## @brief Move in the 4x4 grid world and return the reward.
#  @param s  Current state (0 to 15).
#  @param a  Action index.
#  @return Tuple (next state, reward, episode finished).
def step(s,a):
    if not 0<=s<16 or s in WALLS or not 0<=a<len(MOVES):  # input check added 1 January 2027
        raise ValueError("state must be an open cell 0-15 and action 0-3")
    if s==GOAL:return s,0.,True
    r,c=divmod(s,4);dr,dc=MOVES[a];rr,cc=r+dr,c+dc
    n=rr*4+cc if 0<=rr<4 and 0<=cc<4 else s
    if n in WALLS:n=s
    return n,(1. if n==GOAL else -.04),n==GOAL
## @brief Learn action values by Q-learning with a decaying epsilon-greedy policy.
#  @param episodes  Number of episodes.
#  @param alpha     Learning rate.
#  @param gamma     Discount factor.
#  @return Tuple (Q table, reward for each episode).
def train(episodes=1000,alpha=.2,gamma=.95):
    rng=np.random.default_rng(28);Q=np.zeros((16,4));returns=[]
    for ep in range(episodes):
        s=START;reward=0
        for j in range(100):
            eps=max(.05,1-ep/600)
            a=int(rng.integers(4)) if rng.random()<eps else int(rng.choice(np.flatnonzero(Q[s]==Q[s].max())))
            n,r,done=step(s,a);target=r if done else r+gamma*Q[n].max()
            Q[s,a]+=alpha*(target-Q[s,a]);reward+=r;s=n
            if done:break
        returns.append(reward)
    return Q,np.array(returns)
## @brief Follow the greedy policy from the start state.
#  @param Q  Learned Q table.
#  @return Tuple (route as a list of states, total reward).
def greedy(Q):
    route=[START];s=START;ret=0
    for _ in range(100):
        s,r,done=step(s,int(np.argmax(Q[s])));ret+=r;route.append(s)
        if done:break
    return route,ret
## @brief Train the agent and print the greedy route and reward summary.
def main():
    Q,r=train();route,ret=greedy(Q);print('route',route,'reward',ret,'steps',len(route)-1);print('first and last 100 mean returns',r[:100].mean(),r[-100:].mean());np.savez(HERE/'grid_results.npz',Q=Q,returns=r,route=route)
if __name__=='__main__':main()
