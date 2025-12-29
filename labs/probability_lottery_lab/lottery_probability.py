"""
Lottery Probability Calculator with Birthday Paradox

This module provides functions to calculate probabilities for lottery scenarios
and the birthday paradox, which can be applied to lottery analysis.
"""

import math
from typing import Union


def factorial(n: int) -> int:
    """
    Calculate the factorial of n.
    
    Parameters:
    -----------
    n : int
        Non-negative integer
        
    Returns:
    --------
    int
        n! (n factorial)
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    return math.factorial(n)


def combination(n: int, r: int) -> int:
    """
    Calculate the number of combinations (n choose r).
    
    Parameters:
    -----------
    n : int
        Total number of items
    r : int
        Number of items to choose
        
    Returns:
    --------
    int
        Number of ways to choose r items from n items
    """
    if r > n or r < 0:
        return 0
    return factorial(n) // (factorial(r) * factorial(n - r))


def birthday_paradox_probability(n_people: int, n_days: int = 365) -> float:
    """
    Calculate the probability that at least 2 people share a birthday.
    
    This is the classic birthday paradox problem. It can be generalized
    to lottery scenarios by adjusting n_days to represent the total
    number of possible outcomes.
    
    Parameters:
    -----------
    n_people : int
        Number of people (or lottery tickets)
    n_days : int, optional
        Number of possible days/outcomes (default: 365)
        
    Returns:
    --------
    float
        Probability that at least 2 people share the same birthday/outcome
        
    Examples:
    ---------
    >>> birthday_paradox_probability(23)  # Classic birthday paradox
    0.507297...
    """
    if n_people <= 0:
        return 0.0
    if n_people > n_days:
        return 1.0
    
    # Calculate probability that all birthdays are different
    prob_all_different = 1.0
    for i in range(n_people):
        prob_all_different *= (n_days - i) / n_days
    
    # Probability of at least one match
    return 1 - prob_all_different


def lottery_win_probability(n_total: int, n_draw: int, n_match: int, 
                            n_tickets: int = 1) -> float:
    """
    Calculate the probability of winning a lottery.
    
    Parameters:
    -----------
    n_total : int
        Total number of balls/numbers in the lottery
    n_draw : int
        Number of balls/numbers drawn
    n_match : int
        Number of matching balls/numbers needed to win
    n_tickets : int, optional
        Number of tickets purchased (default: 1)
        
    Returns:
    --------
    float
        Probability of winning with the given parameters
        
    Examples:
    ---------
    >>> lottery_win_probability(49, 6, 6)  # Match all 6 from 49
    7.151123842018516e-08
    """
    if n_match > n_draw or n_draw > n_total:
        return 0.0
    
    # Total possible combinations
    total_combinations = combination(n_total, n_draw)
    
    # Winning combinations (ways to match n_match numbers)
    winning_combinations = combination(n_draw, n_match) * combination(
        n_total - n_draw, n_draw - n_match
    )
    
    # Probability for one ticket
    prob_one_ticket = winning_combinations / total_combinations
    
    # Probability with multiple tickets (assuming different combinations)
    # Using complement: P(at least one win) = 1 - P(all lose)
    prob_all_lose = (1 - prob_one_ticket) ** n_tickets
    
    return 1 - prob_all_lose


def lottery_shared_numbers_probability(n_tickets: int, n_total: int = 49, 
                                      n_draw: int = 6) -> float:
    """
    Calculate the probability that at least 2 lottery tickets share the same numbers.
    
    This applies the birthday paradox concept to lottery tickets.
    
    Parameters:
    -----------
    n_tickets : int
        Number of lottery tickets
    n_total : int, optional
        Total number of balls/numbers in the lottery (default: 49)
    n_draw : int, optional
        Number of balls/numbers drawn per ticket (default: 6)
        
    Returns:
    --------
    float
        Probability that at least 2 tickets have identical numbers
        
    Examples:
    ---------
    >>> lottery_shared_numbers_probability(100)
    0.000356...
    """
    # Total possible unique lottery combinations
    total_combinations = combination(n_total, n_draw)
    
    # Apply birthday paradox formula
    return birthday_paradox_probability(n_tickets, total_combinations)


def expected_tickets_for_duplicate(n_total: int = 49, n_draw: int = 6, 
                                   probability: float = 0.5) -> int:
    """
    Calculate the expected number of lottery tickets needed for a given
    probability of having duplicate number combinations (birthday paradox).
    
    Parameters:
    -----------
    n_total : int, optional
        Total number of balls/numbers in the lottery (default: 49)
    n_draw : int, optional
        Number of balls/numbers drawn per ticket (default: 6)
    probability : float, optional
        Target probability for duplicate (default: 0.5 for 50%)
        
    Returns:
    --------
    int
        Approximate number of tickets needed
        
    Examples:
    ---------
    >>> expected_tickets_for_duplicate(49, 6, 0.5)
    9292
    """
    total_combinations = combination(n_total, n_draw)
    
    # Approximation using birthday paradox formula:
    # n ≈ sqrt(2 * N * ln(1/(1-p)))
    # where N is total combinations, p is probability
    
    if probability <= 0 or probability >= 1:
        raise ValueError("Probability must be between 0 and 1 (exclusive)")
    
    import math
    n_approx = math.sqrt(2 * total_combinations * math.log(1 / (1 - probability)))
    
    return int(math.ceil(n_approx))


def lottery_jackpot_probability(n_total: int = 49, n_draw: int = 6) -> float:
    """
    Calculate the probability of winning the jackpot (matching all numbers).
    
    Parameters:
    -----------
    n_total : int, optional
        Total number of balls/numbers in the lottery (default: 49)
    n_draw : int, optional
        Number of balls/numbers drawn (default: 6)
        
    Returns:
    --------
    float
        Probability of matching all numbers
        
    Examples:
    ---------
    >>> lottery_jackpot_probability(49, 6)
    7.151123842018516e-08
    """
    total_combinations = combination(n_total, n_draw)
    return 1 / total_combinations


def print_lottery_analysis(n_total: int = 49, n_draw: int = 6):
    """
    Print a comprehensive analysis of lottery probabilities.
    
    Parameters:
    -----------
    n_total : int, optional
        Total number of balls/numbers in the lottery (default: 49)
    n_draw : int, optional
        Number of balls/numbers drawn (default: 6)
    """
    print(f"Lottery Analysis: {n_draw} numbers from {n_total}")
    print("=" * 60)
    
    total_combinations = combination(n_total, n_draw)
    print(f"Total possible combinations: {total_combinations:,}")
    
    jackpot_prob = lottery_jackpot_probability(n_total, n_draw)
    print(f"\nJackpot probability (match all {n_draw}): {jackpot_prob:.10f}")
    print(f"Odds: 1 in {int(1/jackpot_prob):,}")
    
    print("\nProbability of matching different numbers:")
    for match in range(n_draw, 2, -1):
        prob = lottery_win_probability(n_total, n_draw, match, 1)
        if prob > 0:
            print(f"  Match {match}: {prob:.10f} (1 in {int(1/prob):,})")
    
    print("\n\nBirthday Paradox Applied to Lottery:")
    print("-" * 60)
    
    test_tickets = [10, 50, 100, 500, 1000, 5000, 10000]
    for n_tickets in test_tickets:
        prob = lottery_shared_numbers_probability(n_tickets, n_total, n_draw)
        print(f"{n_tickets:>6,} tickets: {prob*100:>6.2f}% chance of duplicate numbers")
    
    print("\n\nTickets needed for 50% chance of duplicate numbers:")
    expected = expected_tickets_for_duplicate(n_total, n_draw, 0.5)
    print(f"{expected:,} tickets")


if __name__ == "__main__":
    # Run example analysis
    print("CLASSIC BIRTHDAY PARADOX")
    print("=" * 60)
    prob_23 = birthday_paradox_probability(23)
    print(f"23 people, 365 days: {prob_23*100:.2f}% chance of shared birthday")
    
    prob_50 = birthday_paradox_probability(50)
    print(f"50 people, 365 days: {prob_50*100:.2f}% chance of shared birthday")
    
    print("\n\n")
    print_lottery_analysis()
