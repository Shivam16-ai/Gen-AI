"""
Unit Tests for Token Economics Budget Calculator

Tests the budget calculation logic with various scenarios.
Run with: python -m unittest test_budget.py -v
"""

import unittest
import os
from unittest.mock import patch
from budget import (
    FeatureBudget,
    load_configuration,
    calculate_token_usage,
    calculate_costs,
    calculate_peak_capacity,
    check_rate_limits,
    check_budgets
)


class TestBudgetCalculations(unittest.TestCase):
    """
    Test suite for budget calculation functions.
    """
    
    def setUp(self):
        """
        Set up test fixtures before each test method.
        Creates a sample FeatureBudget with known values.
        """
        # Create a baseline budget configuration for testing
        self.budget = FeatureBudget(
            input_price_per_million=0.30,
            output_price_per_million=1.20,
            requests_per_day=2000,
            avg_input_tokens=1200,
            avg_output_tokens=300,
            peak_requests_per_minute=30,
            rpm_limit=60,
            tpm_limit=100000,
            monthly_budget_usd=50.0,
            daily_budget_usd=2.0,
            safety_margin_percent=20
        )
    
    def test_cost_estimate(self):
        """
        Test 1: Verify cost calculation accuracy.
        
        Given:
            - 2000 requests/day
            - 1200 input tokens/request
            - 300 output tokens/request
            - $0.30 per million input tokens
            - $1.20 per million output tokens
        
        Expected:
            - Input tokens/day: 2,400,000
            - Output tokens/day: 600,000
            - Daily cost: $1.44
            - Monthly cost: $43.20
        """
        # Calculate token usage
        calculate_token_usage(self.budget)
        
        # Verify token calculations
        self.assertEqual(self.budget.input_tokens_per_day, 2_400_000,
                        "Input tokens per day should be 2,400,000")
        self.assertEqual(self.budget.output_tokens_per_day, 600_000,
                        "Output tokens per day should be 600,000")
        self.assertEqual(self.budget.total_tokens_per_day, 3_000_000,
                        "Total tokens per day should be 3,000,000")
        
        # Calculate costs
        calculate_costs(self.budget)
        
        # Verify cost calculations
        # Input cost: 2,400,000 / 1,000,000 * 0.30 = $0.72
        # Output cost: 600,000 / 1,000,000 * 1.20 = $0.72
        # Total daily: $0.72 + $0.72 = $1.44
        self.assertAlmostEqual(self.budget.daily_cost, 1.44, places=2,
                              msg="Daily cost should be $1.44")
        
        # Monthly: $1.44 * 30 = $43.20
        self.assertAlmostEqual(self.budget.monthly_cost, 43.20, places=2,
                              msg="Monthly cost should be $43.20")
        
        print("\n✓ Test 1 PASSED: Cost estimates are accurate")
    
    def test_capacity_passes(self):
        """
        Test 2: Verify that baseline configuration passes all checks.
        
        This test ensures that the sample configuration in .env
        is designed to pass all rate limits and budget constraints.
        
        Expected:
            - Peak RPM with 20% margin: 36 (passes 60 limit)
            - Peak TPM with 20% margin: 54,000 (passes 100,000 limit)
            - Daily cost: $1.44 (passes $2.00 budget)
            - Monthly cost: $43.20 (passes $50.00 budget)
        """
        # Calculate all required values
        calculate_token_usage(self.budget)
        calculate_costs(self.budget)
        calculate_peak_capacity(self.budget)
        
        # Verify peak capacity calculations
        # Peak RPM: 30 * 1.20 = 36
        self.assertEqual(self.budget.peak_rpm_with_margin, 36,
                        "Peak RPM with 20% margin should be 36")
        
        # Peak TPM: 36 * (1200 + 300) = 36 * 1500 = 54,000
        self.assertEqual(self.budget.peak_tpm_with_margin, 54_000,
                        "Peak TPM with 20% margin should be 54,000")
        
        # Check rate limits
        rpm_passes, tpm_passes = check_rate_limits(self.budget)
        self.assertTrue(rpm_passes, "RPM should pass: 36 ≤ 60")
        self.assertTrue(tpm_passes, "TPM should pass: 54,000 ≤ 100,000")
        
        # Check budgets
        daily_passes, monthly_passes = check_budgets(self.budget)
        self.assertTrue(daily_passes, "Daily budget should pass: $1.44 ≤ $2.00")
        self.assertTrue(monthly_passes, "Monthly budget should pass: $43.20 ≤ $50.00")
        
        print("✓ Test 2 PASSED: All capacity checks pass with baseline config")
    
    def test_rpm_limit_fails(self):
        """
        Test 3: Verify RPM limit detection when exceeded.
        
        Scenario: Traffic spike causes peak RPM to exceed provider limit.
        
        Given:
            - Peak RPM: 55 requests/minute
            - Safety margin: 20% → 55 * 1.20 = 66
            - RPM limit: 60
        
        Expected:
            - RPM check should FAIL (66 > 60)
            - System should recommend REVISE
        """
        # Modify budget to create an RPM limit violation
        self.budget.peak_requests_per_minute = 55  # Will become 66 with margin
        
        # Calculate values
        calculate_token_usage(self.budget)
        calculate_costs(self.budget)
        calculate_peak_capacity(self.budget)
        
        # Verify peak RPM calculation
        # 55 * 1.20 = 66
        self.assertEqual(self.budget.peak_rpm_with_margin, 66,
                        "Peak RPM with 20% margin should be 66")
        
        # Check rate limits - RPM should fail
        rpm_passes, tpm_passes = check_rate_limits(self.budget)
        self.assertFalse(rpm_passes, "RPM should fail: 66 > 60")
        self.assertTrue(tpm_passes, "TPM should still pass")
        
        print("✓ Test 3 PASSED: RPM limit violation detected correctly")
    
    def test_monthly_budget_fails(self):
        """
        Test 4: Verify monthly budget detection when exceeded.
        
        Scenario: Increased usage causes monthly cost to exceed budget.
        
        Given:
            - Daily requests: 5000 (increased from 2000)
            - This increases costs proportionally
            - Monthly budget: $50.00
        
        Expected:
            - Monthly cost: $108.00 (5000/2000 * $43.20)
            - Monthly budget check should FAIL ($108.00 > $50.00)
        """
        # Increase daily requests to push monthly cost over budget
        self.budget.requests_per_day = 5000
        
        # Calculate values
        calculate_token_usage(self.budget)
        calculate_costs(self.budget)
        calculate_peak_capacity(self.budget)
        
        # Verify token calculations
        # Input: 5000 * 1200 = 6,000,000
        self.assertEqual(self.budget.input_tokens_per_day, 6_000_000,
                        "Input tokens should be 6,000,000")
        # Output: 5000 * 300 = 1,500,000
        self.assertEqual(self.budget.output_tokens_per_day, 1_500_000,
                        "Output tokens should be 1,500,000")
        
        # Verify cost calculations
        # Input cost: 6,000,000 / 1,000,000 * 0.30 = $1.80
        # Output cost: 1,500,000 / 1,000,000 * 1.20 = $1.80
        # Daily: $3.60
        self.assertAlmostEqual(self.budget.daily_cost, 3.60, places=2,
                              msg="Daily cost should be $3.60")
        
        # Monthly: $3.60 * 30 = $108.00
        self.assertAlmostEqual(self.budget.monthly_cost, 108.00, places=2,
                              msg="Monthly cost should be $108.00")
        
        # Check budgets - monthly should fail
        daily_passes, monthly_passes = check_budgets(self.budget)
        self.assertFalse(monthly_passes, 
                        "Monthly budget should fail: $108.00 > $50.00")
        self.assertFalse(daily_passes,
                        "Daily budget should also fail: $3.60 > $2.00")
        
        print("✓ Test 4 PASSED: Monthly budget violation detected correctly")
    
    def test_token_usage_calculation(self):
        """
        Additional test: Verify token usage calculation logic.
        """
        calculate_token_usage(self.budget)
        
        # Verify the formula: requests_per_day × avg_tokens
        expected_input = self.budget.requests_per_day * self.budget.avg_input_tokens
        expected_output = self.budget.requests_per_day * self.budget.avg_output_tokens
        expected_total = expected_input + expected_output
        
        self.assertEqual(self.budget.input_tokens_per_day, expected_input)
        self.assertEqual(self.budget.output_tokens_per_day, expected_output)
        self.assertEqual(self.budget.total_tokens_per_day, expected_total)
    
    def test_safety_margin_application(self):
        """
        Additional test: Verify safety margin is applied correctly.
        """
        calculate_token_usage(self.budget)
        calculate_peak_capacity(self.budget)
        
        # Verify safety margin calculation
        expected_rpm = int(self.budget.peak_requests_per_minute * 1.20)
        self.assertEqual(self.budget.peak_rpm_with_margin, expected_rpm,
                        "Safety margin should be applied to RPM")
        
        # Verify TPM calculation
        tokens_per_request = self.budget.avg_input_tokens + self.budget.avg_output_tokens
        expected_tpm = expected_rpm * tokens_per_request
        self.assertEqual(self.budget.peak_tpm_with_margin, expected_tpm,
                        "TPM should be calculated from RPM with margin")
    
    def test_zero_tokens_scenario(self):
        """
        Additional test: Handle edge case with zero output tokens.
        """
        self.budget.avg_output_tokens = 0
        
        calculate_token_usage(self.budget)
        calculate_costs(self.budget)
        
        # Should only have input token costs
        expected_daily_cost = (self.budget.input_tokens_per_day / 1_000_000) * \
                             self.budget.input_price_per_million
        
        self.assertAlmostEqual(self.budget.daily_cost, expected_daily_cost, places=2)
        self.assertEqual(self.budget.output_tokens_per_day, 0)


def run_tests():
    """
    Run all tests and display results.
    """
    # Create test suite
    suite = unittest.TestLoader().loadTestsFromTestCase(TestBudgetCalculations)
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "=" * 70)
    print(" TEST SUMMARY ".center(70, "="))
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("\n✓ All tests PASSED!")
        print("=" * 70)
        return 0
    else:
        print("\n✗ Some tests FAILED")
        print("=" * 70)
        return 1


if __name__ == "__main__":
    exit_code = run_tests()
    exit(exit_code)
