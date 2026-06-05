import random
import math
import matplotlib.pyplot as plt
import numpy as np

dice = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
N = 10
risks = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95]

# -------------------------------------------------------------------
# 1. Optimal Mathematical Approach (Dynamic Programming)
# -------------------------------------------------------------------
def optimal_expected_values(N, faces=20):
    """
    Calculates the exact expected values of playing the game with optimal strategy.
    Returns a list E where E[n] is the expected value of having n turns remaining
    with a newly rolled die.
    """
    E = [0] * (N + 1)
    for n in range(1, N + 1):
        # E[n] is the average of taking the max of either keeping the roll `x` for `n` turns,
        # or rerolling which gives expected value E[n-1]
        E[n] = sum(max(n * x, E[n-1]) for x in range(1, faces + 1)) / faces
    return E

# -------------------------------------------------------------------
# 2. Original Simulation Approach (Optimized with Vectorization)
# -------------------------------------------------------------------
def plot_risks():
    mean_return = []
    std_return = []
    for risk in risks:
        results = simulate_games_vectorized(risk)
        mean_return.append(np.mean(results))
        std_return.append(np.std(results))
        
    ax = plt.axes()
    ax.errorbar(risks, mean_return, std_return, linestyle='None', marker='o', color='r', capsize=3, label='Heuristic Strategy')
    
    # Simulate true optimal policy
    optimal_E = optimal_expected_values(N, faces=20)
    optimal_results = simulate_optimal_policy_vectorized(optimal_E)
    optimal_mean = np.mean(optimal_results)
    
    # Plot true optimal policy as a horizontal line benchmark
    ax.axhline(y=optimal_mean, color='g', linestyle='-', label=f'True Optimal Strategy (Simulated: {optimal_mean:.2f})')
    
    ax.set_xlabel('Risk')
    ax.set_ylabel('Mean Return')
    ax.set_title('Simulation Results Across Risk Thresholds')
    ax.legend()

def simulate_games_vectorized(risk, runs=1000, turns=N, faces=20):
    """
    Vectorized version of the original game simulation. 
    Simulates thousands of games simultaneously for blazing fast performance.
    """
    purses = np.zeros(runs)
    # Initial roll for all games
    x = np.random.randint(1, faces + 1, size=runs)
    
    for n in range(turns, 0, -1):
        p = x / faces
        # Calculate boolean array of which games decide to reroll
        reroll_mask = x < ((n * np.log(p) / np.log(risk)) - 1)
        
        # Reroll the ones that need it
        x[reroll_mask] = np.random.randint(1, faces + 1, size=np.sum(reroll_mask))
        
        # Add to purse for those that kept it
        purses[~reroll_mask] += x[~reroll_mask]
        
    return purses

def simulate_optimal_policy_vectorized(E, runs=1000, turns=N, faces=20):
    """
    Simulates games using the true mathematically optimal stopping policy from Dynamic Programming.
    """
    purses = np.zeros(runs)
    x = np.random.randint(1, faces + 1, size=runs)
    
    for n in range(turns, 0, -1):
        # Optimal policy: reroll if keeping yields less expected value than rerolling
        # i.e. n * x < E[n-1]
        reroll_mask = (n * x) < E[n-1]
        
        x[reroll_mask] = np.random.randint(1, faces + 1, size=np.sum(reroll_mask))
        purses[~reroll_mask] += x[~reroll_mask]
        
    return purses

if __name__ == "__main__":
    # Calculate and print the exact optimal expected value
    optimal_E = optimal_expected_values(N, faces=20)
    print(f"Optimal Expected Return (Mathematically exact): {optimal_E[N]:.2f}")
    
    print("\nRunning Risk Simulation...")
    # Run the optimized vector simulation and plot
    plot_risks()
    plt.show()
