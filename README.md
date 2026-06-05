# "Rolling in the Deep" - A Jane Street Mock Interview Dice Problem

This repository contains an approach to solve a classic dice probability problem posed by Jane Street, which I've nicknamed "Rolling in the Deep". The problem was featured in [this mock interview video](https://youtu.be/NT_I1MjckaU).

## Problem Summary
The game is played over $N$ turns with a $20$-sided die. At each turn, you have the current face value of the die. You can choose to:
1. **Bank:** Add the current die's face value to your total score. The die face remains the same for the remaining turns. This means you will score the current face value for all the subsequent turns.
2. **Reroll:** Roll the die again. You score 0 for this turn, but you get a new die face for the subsequent turns.

The goal is to maximize your expected total score.

## Approaches

### 1. The True Optimal Strategy (Dynamic Programming)
The exact expected value of the optimal strategy can be calculated mathematically using Dynamic Programming.
Let $E[n]$ be the expected value of having $n$ turns remaining with a newly rolled die.
If your roll is $x$, you can choose to keep it (gaining $n \times x$) or reroll it (giving an expected return of $E[n-1]$).
The true optimal expected value before rolling is:
$$ E[n] = \frac{1}{20} \sum_{x=1}^{20} \max(n \times x, E[n-1]) $$
This DP not only gives the optimal return but also reveals the true optimal stopping policy: you should reroll if and only if $n \times x < E[n-1]$. No heuristic hyperparameter is needed!

### 2. Heuristic Simulation (The Initial Approach)
The provided Jupyter Notebook and initial python script implement a heuristic approach parameterized by a `risk` tolerance. At each turn with $n$ remaining turns, current die face $x$, and $p$ being the probability of rolling $\le x$, the strategy decides to reroll if:

$$ x < \left( n \cdot \frac{\ln(p)}{\ln(\text{risk})} - 1 \right) $$

A Monte Carlo simulation is run across a range of `risk` values (from 0.05 to 0.95) to empirically find the risk threshold that yields the highest mean return. The script uses `matplotlib` to plot the expected values and standard deviations for different risk thresholds. 

## Files
- `src/janestreetquestion.py`: Python script including both the mathematically exact optimal calculation and the vectorized heuristic simulation.
- `notebooks/janestreetquestion.ipynb`: A Jupyter Notebook containing the heuristic simulation logic and plots.
- `docs/MockInterviewQuestion.pdf` / `docs/jane street problem.pdf`: Supporting problem documentation.
- `requirements.txt`: Python package dependencies.

## Suggested Improvements
- We have added the DP optimal expected value calculation to `janestreetquestion.py`.
- We have introduced a simulation of the true DP optimal policy to plot an "upper bound" optimal return on top of the heuristic risk simulations.
