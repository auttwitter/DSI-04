# Lottery Probability Calculator with Birthday Paradox

This lab explores probability calculations for lottery scenarios and demonstrates the famous **birthday paradox**, showing how it applies to lottery ticket combinations.

## Overview

The birthday paradox is a fascinating probability problem that demonstrates how our intuition about probability can be misleading. It asks: "How many people need to be in a room before there's a 50% chance that at least two people share the same birthday?"

The answer is surprisingly low: **just 23 people!**

This same principle can be applied to lottery tickets to calculate the probability that multiple tickets share the same number combinations.

## Contents

### Files

- **`lottery_probability.py`**: Python module containing all probability calculation functions
- **`lottery-analysis.ipynb`**: Jupyter notebook with interactive examples and visualizations
- **`README.md`**: This file

### Functions Available

The `lottery_probability.py` module provides the following functions:

#### Birthday Paradox

- `birthday_paradox_probability(n_people, n_days=365)`: Calculate the probability that at least 2 people share a birthday
  - Can be generalized to any scenario by changing `n_days` to represent different possible outcomes

#### Lottery Calculations

- `lottery_win_probability(n_total, n_draw, n_match, n_tickets=1)`: Calculate the probability of winning a lottery
  - `n_total`: Total numbers to choose from (e.g., 49)
  - `n_draw`: How many numbers are drawn (e.g., 6)
  - `n_match`: How many numbers you need to match to win
  - `n_tickets`: Number of tickets purchased

- `lottery_jackpot_probability(n_total=49, n_draw=6)`: Calculate the probability of winning the jackpot (matching all numbers)

- `lottery_shared_numbers_probability(n_tickets, n_total=49, n_draw=6)`: Calculate the probability that at least 2 lottery tickets share the same numbers (birthday paradox applied to lottery)

- `expected_tickets_for_duplicate(n_total=49, n_draw=6, probability=0.5)`: Calculate how many tickets are needed for a given probability of duplicate combinations

#### Utility Functions

- `combination(n, r)`: Calculate binomial coefficient (n choose r)
- `print_lottery_analysis(n_total=49, n_draw=6)`: Print a comprehensive analysis of lottery probabilities

## Quick Start

### Running the Python Module

```bash
cd /path/to/labs/probability_lottery_lab
python lottery_probability.py
```

This will print an analysis of the classic birthday paradox and a standard 6/49 lottery.

### Using the Jupyter Notebook

1. Start Jupyter:
   ```bash
   jupyter notebook
   ```

2. Open `lottery-analysis.ipynb`

3. Run all cells to see:
   - Birthday paradox visualization
   - Lottery probability calculations
   - Real-world examples (Powerball, EuroMillions)
   - Interactive custom calculations

### Using the Module in Your Own Code

```python
from lottery_probability import (
    birthday_paradox_probability,
    lottery_win_probability,
    lottery_shared_numbers_probability,
    expected_tickets_for_duplicate
)

# Classic birthday paradox
prob = birthday_paradox_probability(23)
print(f"23 people: {prob*100:.2f}% chance of shared birthday")

# Lottery jackpot probability (6 from 49)
prob = lottery_win_probability(49, 6, 6, 1)
print(f"Jackpot probability: {prob:.10f}")
print(f"Odds: 1 in {int(1/prob):,}")

# Birthday paradox applied to lottery
prob = lottery_shared_numbers_probability(5000, 49, 6)
print(f"5,000 tickets: {prob*100:.2f}% chance of duplicates")

# How many tickets for 50% duplicate probability?
n = expected_tickets_for_duplicate(49, 6, 0.5)
print(f"Need {n:,} tickets for 50% chance of duplicates")
```

## Key Concepts

### The Birthday Paradox

The birthday paradox shows that in a group of just 23 people, there's a **50.73%** chance that at least two people share the same birthday. This seems impossible at first, but it's true!

**Why it works:**
- We're not asking "what's the probability someone shares YOUR birthday"
- We're asking "what's the probability ANY two people share A birthday"
- The number of possible pairs grows much faster than you might expect

With 23 people, there are **253 possible pairs** of people, and each pair has a 1/365 chance of matching.

### Birthday Paradox Formula

The probability that at least one pair matches is:

```
P(at least one match) = 1 - P(all different)

P(all different) = (N/N) × ((N-1)/N) × ((N-2)/N) × ... × ((N-n+1)/N)
```

Where:
- N = total number of possible outcomes (e.g., 365 days)
- n = number of items (e.g., people)

### Applied to Lottery

For a lottery with C possible combinations:
- C = combination(n_total, n_draw)
- For 6/49 lottery: C = 13,983,816

Using the birthday paradox formula:
- You need approximately **√(2 × C × ln(2))** tickets for 50% probability of duplicates
- For 6/49: approximately **4,403 tickets**

## Examples

### Example 1: Classic Birthday Paradox

```python
from lottery_probability import birthday_paradox_probability

for n in [10, 23, 30, 50, 70]:
    prob = birthday_paradox_probability(n)
    print(f"{n} people: {prob*100:.2f}% chance")
```

Output:
```
10 people: 11.69% chance
23 people: 50.73% chance
30 people: 70.63% chance
50 people: 97.04% chance
70 people: 99.92% chance
```

### Example 2: Lottery Probabilities

```python
from lottery_probability import lottery_win_probability

# 6/49 lottery probabilities
print("Probability of matching:")
for match in [3, 4, 5, 6]:
    prob = lottery_win_probability(49, 6, match, 1)
    print(f"  {match} numbers: 1 in {int(1/prob):,}")
```

Output:
```
Probability of matching:
  3 numbers: 1 in 56
  4 numbers: 1 in 1,032
  5 numbers: 1 in 54,200
  6 numbers: 1 in 13,983,816
```

### Example 3: Duplicate Lottery Tickets

```python
from lottery_probability import lottery_shared_numbers_probability

for n_tickets in [100, 1000, 5000, 10000]:
    prob = lottery_shared_numbers_probability(n_tickets, 49, 6)
    print(f"{n_tickets:,} tickets: {prob*100:.2f}% duplicate chance")
```

Output:
```
100 tickets: 0.04% duplicate chance
1,000 tickets: 3.51% duplicate chance
5,000 tickets: 59.09% duplicate chance
10,000 tickets: 97.20% duplicate chance
```

## Real-World Applications

### 1. Lottery Syndicates
Understanding duplicate probability helps lottery syndicates avoid buying tickets with the same numbers.

### 2. Random ID Generation
The birthday paradox applies to generating random IDs - you need fewer IDs than you might think before collisions become likely.

### 3. Hash Functions
Cryptographic hash functions must account for the birthday paradox when considering collision resistance.

### 4. Data Deduplication
In large datasets, the probability of duplicate records follows birthday paradox principles.

## Mathematical Background

### Combinations

The number of ways to choose r items from n items (without regard to order):

```
C(n, r) = n! / (r! × (n-r)!)
```

For a 6/49 lottery:
```
C(49, 6) = 49! / (6! × 43!) = 13,983,816
```

### Complement Rule

Instead of calculating "at least one match" directly, we calculate "all different" and subtract from 1:

```
P(at least one match) = 1 - P(all different)
```

This is much easier to compute!

## References

- [Birthday Problem - Wikipedia](https://en.wikipedia.org/wiki/Birthday_problem)
- [Lottery Mathematics - Wikipedia](https://en.wikipedia.org/wiki/Lottery_mathematics)
- Understanding Probability Theory (Henk Tijms)

## Requirements

- Python 3.6+
- NumPy (for notebook visualizations)
- Matplotlib (for notebook visualizations)
- Jupyter Notebook (optional, for interactive examples)

## Installation

No special installation required. The module uses only Python standard library. For the notebook:

```bash
pip install numpy matplotlib jupyter
```

## License

This is educational material created as part of the Data Science Immersive program.

## Contributing

Feel free to extend this lab with additional probability calculations or lottery scenarios!

## Author

Created as part of Data Science Immersive at General Assembly and True Digital Academy.
