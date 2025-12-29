"""
Test suite for lottery probability calculations.

This module tests the correctness of probability calculations
using known values and mathematical properties.
"""

import sys
import math
from lottery_probability import (
    birthday_paradox_probability,
    lottery_win_probability,
    lottery_shared_numbers_probability,
    expected_tickets_for_duplicate,
    lottery_jackpot_probability,
    combination,
    factorial
)


def test_factorial():
    """Test factorial calculations."""
    print("Testing factorial...")
    assert factorial(0) == 1, "0! should be 1"
    assert factorial(1) == 1, "1! should be 1"
    assert factorial(5) == 120, "5! should be 120"
    assert factorial(10) == 3628800, "10! should be 3628800"
    print("  ✓ Factorial tests passed")


def test_combination():
    """Test combination calculations."""
    print("Testing combinations...")
    assert combination(5, 0) == 1, "C(5,0) should be 1"
    assert combination(5, 5) == 1, "C(5,5) should be 1"
    assert combination(5, 2) == 10, "C(5,2) should be 10"
    assert combination(10, 3) == 120, "C(10,3) should be 120"
    assert combination(49, 6) == 13983816, "C(49,6) should be 13,983,816"
    assert combination(5, 6) == 0, "C(5,6) should be 0 (r > n)"
    print("  ✓ Combination tests passed")


def test_birthday_paradox():
    """Test birthday paradox calculations with known values."""
    print("Testing birthday paradox...")
    
    # Known value: 23 people gives ~50.73% probability
    prob_23 = birthday_paradox_probability(23, 365)
    assert 0.507 < prob_23 < 0.508, f"23 people should give ~50.7%, got {prob_23*100:.2f}%"
    
    # Edge cases
    assert birthday_paradox_probability(1, 365) == 0.0, "1 person should have 0% probability"
    assert birthday_paradox_probability(366, 365) == 1.0, "366 people should have 100% probability"
    
    # Known value: 50 people gives ~97%
    prob_50 = birthday_paradox_probability(50, 365)
    assert 0.96 < prob_50 < 0.98, f"50 people should give ~97%, got {prob_50*100:.2f}%"
    
    # Monotonicity: probability should increase with more people
    prob_20 = birthday_paradox_probability(20, 365)
    prob_25 = birthday_paradox_probability(25, 365)
    assert prob_20 < prob_25, "Probability should increase with more people"
    
    print("  ✓ Birthday paradox tests passed")


def test_lottery_probabilities():
    """Test lottery probability calculations."""
    print("Testing lottery probabilities...")
    
    # 6/49 lottery jackpot
    prob_jackpot = lottery_jackpot_probability(49, 6)
    expected_jackpot = 1 / 13983816
    assert abs(prob_jackpot - expected_jackpot) < 1e-10, "Jackpot probability incorrect"
    
    # Matching all numbers should equal jackpot probability
    prob_match_6 = lottery_win_probability(49, 6, 6, 1)
    assert abs(prob_match_6 - prob_jackpot) < 1e-10, "Match 6 should equal jackpot"
    
    # Multiple tickets should increase probability
    prob_1_ticket = lottery_win_probability(49, 6, 6, 1)
    prob_2_tickets = lottery_win_probability(49, 6, 6, 2)
    assert prob_2_tickets > prob_1_ticket, "More tickets should increase probability"
    assert prob_2_tickets < 2 * prob_1_ticket, "Probability shouldn't scale linearly"
    
    # Matching fewer numbers should be more likely
    prob_match_3 = lottery_win_probability(49, 6, 3, 1)
    prob_match_6 = lottery_win_probability(49, 6, 6, 1)
    assert prob_match_3 > prob_match_6, "Matching fewer numbers should be more likely"
    
    # Probabilities should be between 0 and 1
    for match in range(1, 7):
        prob = lottery_win_probability(49, 6, match, 1)
        assert 0 <= prob <= 1, f"Probability for matching {match} out of bounds"
    
    print("  ✓ Lottery probability tests passed")


def test_lottery_shared_numbers():
    """Test birthday paradox applied to lottery."""
    print("Testing lottery shared numbers...")
    
    # More tickets should increase probability of duplicates
    prob_100 = lottery_shared_numbers_probability(100, 49, 6)
    prob_1000 = lottery_shared_numbers_probability(1000, 49, 6)
    assert prob_1000 > prob_100, "More tickets should increase duplicate probability"
    
    # Very few tickets should have very low probability
    prob_10 = lottery_shared_numbers_probability(10, 49, 6)
    assert prob_10 < 0.001, "10 tickets should have very low duplicate probability"
    
    # Probabilities should be between 0 and 1
    assert 0 <= prob_100 <= 1, "Probability should be between 0 and 1"
    assert 0 <= prob_1000 <= 1, "Probability should be between 0 and 1"
    
    print("  ✓ Lottery shared numbers tests passed")


def test_expected_tickets():
    """Test expected tickets for duplicate calculation."""
    print("Testing expected tickets for duplicate...")
    
    # For 50% probability, should be reasonable number
    expected_50 = expected_tickets_for_duplicate(49, 6, 0.5)
    assert 3000 < expected_50 < 6000, f"Expected tickets for 50% seems wrong: {expected_50}"
    
    # Higher probability should require more tickets
    expected_50 = expected_tickets_for_duplicate(49, 6, 0.5)
    expected_90 = expected_tickets_for_duplicate(49, 6, 0.9)
    assert expected_90 > expected_50, "Higher probability should require more tickets"
    
    # Verify the calculation is approximately correct
    actual_prob = lottery_shared_numbers_probability(expected_50, 49, 6)
    assert 0.4 < actual_prob < 0.6, f"Expected tickets calculation seems off: {actual_prob*100:.1f}%"
    
    print("  ✓ Expected tickets tests passed")


def test_mathematical_properties():
    """Test mathematical properties of probability functions."""
    print("Testing mathematical properties...")
    
    # Sum of all mutually exclusive probabilities should not exceed 1
    # (This is a sanity check, not a precise test since lottery prizes overlap)
    
    # Birthday paradox: probability should approach 1 as n approaches N
    for days in [10, 50, 100]:
        prob_equal = birthday_paradox_probability(days, days)
        prob_more = birthday_paradox_probability(days + 1, days)
        assert prob_more == 1.0, "More people than days should guarantee a match"
        assert prob_equal > 0.99, "Equal people and days should have very high probability"
    
    # Complementary probability
    prob_match = birthday_paradox_probability(23, 365)
    # Calculate probability of no match manually
    prob_no_match = 1.0
    for i in range(23):
        prob_no_match *= (365 - i) / 365
    assert abs((1 - prob_no_match) - prob_match) < 1e-10, "Complement calculation error"
    
    print("  ✓ Mathematical property tests passed")


def run_all_tests():
    """Run all test suites."""
    print("\n" + "=" * 60)
    print("Running Lottery Probability Tests")
    print("=" * 60 + "\n")
    
    try:
        test_factorial()
        test_combination()
        test_birthday_paradox()
        test_lottery_probabilities()
        test_lottery_shared_numbers()
        test_expected_tickets()
        test_mathematical_properties()
        
        print("\n" + "=" * 60)
        print("✓ ALL TESTS PASSED!")
        print("=" * 60 + "\n")
        return True
        
    except AssertionError as e:
        print(f"\n✗ TEST FAILED: {e}\n")
        return False
    except Exception as e:
        print(f"\n✗ UNEXPECTED ERROR: {e}\n")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
