#!/usr/bin/env python3
"""
Example usage of the lottery probability calculator.

This script demonstrates the key features of the probability module
with practical examples.
"""

from lottery_probability import (
    birthday_paradox_probability,
    lottery_win_probability,
    lottery_shared_numbers_probability,
    expected_tickets_for_duplicate,
    combination
)


def example_1_birthday_paradox():
    """Demonstrate the classic birthday paradox."""
    print("=" * 70)
    print("EXAMPLE 1: THE CLASSIC BIRTHDAY PARADOX")
    print("=" * 70)
    print("\nQuestion: How many people needed for 50% chance of shared birthday?")
    print("Answer: Just 23 people!\n")
    
    print(f"{'People':<10} {'Probability':<15} {'Percentage'}")
    print("-" * 70)
    for n in [10, 15, 20, 23, 25, 30, 40, 50, 70]:
        prob = birthday_paradox_probability(n)
        print(f"{n:<10} {prob:<15.6f} {prob*100:>6.2f}%")
    
    print("\nNotice how quickly the probability rises!")
    print("By 50 people, it's almost certain (97%).")


def example_2_lottery_basics():
    """Demonstrate basic lottery probability calculations."""
    print("\n\n" + "=" * 70)
    print("EXAMPLE 2: BASIC LOTTERY PROBABILITIES (6/49 Lottery)")
    print("=" * 70)
    
    total_combinations = combination(49, 6)
    print(f"\nTotal possible combinations: {total_combinations:,}")
    
    print(f"\n{'Match':<8} {'Probability':<20} {'Odds'}")
    print("-" * 70)
    for match in range(3, 7):
        prob = lottery_win_probability(49, 6, match, 1)
        if prob > 0:
            odds = int(1 / prob)
            print(f"{match} of 6  {prob:<20.10f} 1 in {odds:,}")
    
    print("\nConclusion: Matching all 6 numbers is extremely unlikely!")


def example_3_multiple_tickets():
    """Show the effect of buying multiple tickets."""
    print("\n\n" + "=" * 70)
    print("EXAMPLE 3: EFFECT OF BUYING MULTIPLE TICKETS")
    print("=" * 70)
    print("\nFor 6/49 lottery jackpot (match all 6 numbers):\n")
    
    print(f"{'Tickets':<15} {'Win Probability':<25} {'Percentage'}")
    print("-" * 70)
    for n_tickets in [1, 10, 100, 1000, 10000, 100000]:
        prob = lottery_win_probability(49, 6, 6, n_tickets)
        print(f"{n_tickets:<15,} {prob:<25.10f} {prob*100:.8f}%")
    
    print("\nConclusion: Even with 100,000 tickets, your chance is less than 1%!")


def example_4_birthday_paradox_lottery():
    """Apply birthday paradox to lottery tickets."""
    print("\n\n" + "=" * 70)
    print("EXAMPLE 4: BIRTHDAY PARADOX APPLIED TO LOTTERY")
    print("=" * 70)
    print("\nQuestion: How many lottery tickets until duplicates become likely?")
    print("(For 6/49 lottery with 13,983,816 possible combinations)\n")
    
    print(f"{'Tickets':<15} {'Duplicate Probability':<25} {'Percentage'}")
    print("-" * 70)
    for n_tickets in [100, 500, 1000, 2000, 3000, 4000, 5000, 7000, 10000]:
        prob = lottery_shared_numbers_probability(n_tickets, 49, 6)
        print(f"{n_tickets:<15,} {prob:<25.6f} {prob*100:>6.2f}%")
    
    expected = expected_tickets_for_duplicate(49, 6, 0.5)
    print(f"\nFor 50% probability of duplicates: ~{expected:,} tickets")
    
    total_combinations = combination(49, 6)
    ratio = expected / total_combinations
    print(f"That's only {ratio*100:.4f}% of all possible combinations!")


def example_5_different_lotteries():
    """Compare different lottery formats."""
    print("\n\n" + "=" * 70)
    print("EXAMPLE 5: COMPARING DIFFERENT LOTTERY FORMATS")
    print("=" * 70)
    print()
    
    lotteries = [
        ("6/49 (UK Lotto, Canada)", 49, 6),
        ("5/50 (EuroMillions main)", 50, 5),
        ("5/69 (Powerball main)", 69, 5),
        ("5/70 (Mega Millions main)", 70, 5),
    ]
    
    print(f"{'Lottery':<30} {'Combinations':<15} {'Jackpot Odds'}")
    print("-" * 70)
    for name, n_total, n_draw in lotteries:
        combos = combination(n_total, n_draw)
        prob = lottery_win_probability(n_total, n_draw, n_draw, 1)
        odds = int(1 / prob) if prob > 0 else 0
        print(f"{name:<30} {combos:>14,} 1 in {odds:>13,}")
    
    print("\nNote: Powerball and Mega Millions have additional bonus numbers,")
    print("making actual odds much worse (1 in 292 million for Powerball).")


def example_6_practical_question():
    """Answer a practical question."""
    print("\n\n" + "=" * 70)
    print("EXAMPLE 6: PRACTICAL QUESTION")
    print("=" * 70)
    print("\nQuestion: In a lottery syndicate of 100 people, each buying 1 ticket")
    print("with randomly chosen numbers for a 6/49 lottery, what's the probability")
    print("that at least 2 people accidentally choose the same numbers?")
    print()
    
    prob = lottery_shared_numbers_probability(100, 49, 6)
    print(f"Answer: {prob*100:.4f}%")
    print("\nConclusion: Very unlikely! The syndicate is probably safe from duplicates.")
    print("However, with thousands of tickets, duplicates become much more likely.")


def main():
    """Run all examples."""
    print("\n")
    print("#" * 70)
    print("#" + " " * 68 + "#")
    print("#" + "  LOTTERY PROBABILITY CALCULATOR - EXAMPLES".center(68) + "#")
    print("#" + "  Birthday Paradox Applied to Lottery Tickets".center(68) + "#")
    print("#" + " " * 68 + "#")
    print("#" * 70)
    
    example_1_birthday_paradox()
    example_2_lottery_basics()
    example_3_multiple_tickets()
    example_4_birthday_paradox_lottery()
    example_5_different_lotteries()
    example_6_practical_question()
    
    print("\n\n" + "=" * 70)
    print("KEY TAKEAWAYS")
    print("=" * 70)
    print("""
1. The birthday paradox is counter-intuitive but mathematically sound.
   
2. Lottery odds are astronomical - matching all numbers is extremely rare.
   
3. Buying more tickets helps, but not as much as you might think.
   
4. Even with millions of possible combinations, you don't need that many
   tickets before duplicates become likely (birthday paradox).
   
5. For a 50% chance of duplicate lottery tickets (6/49), you only need
   about 4,400 tickets - not millions!
   
6. Understanding probability helps make informed decisions about
   lottery participation and risk assessment.
""")
    print("=" * 70)
    print("\nFor more details, see the Jupyter notebook: lottery-analysis.ipynb")
    print("Or read the README.md for function documentation.\n")


if __name__ == "__main__":
    main()
