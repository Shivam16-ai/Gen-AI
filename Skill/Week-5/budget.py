"""
Token Economics Budget Calculator
Estimates LLM API costs, rate limits, and budget feasibility before building features.

Author: Token Economics Project
Python Version: 3.10+
"""

import os
from dataclasses import dataclass
from typing import Tuple
from dotenv import load_dotenv


@dataclass
class FeatureBudget:
    """
    Data class to store all budget-related configuration and calculations.
    
    Attributes:
        Pricing:
            input_price_per_million: Cost per million input tokens (USD)
            output_price_per_million: Cost per million output tokens (USD)
        
        Usage Patterns:
            requests_per_day: Expected daily API requests
            avg_input_tokens: Average input tokens per request
            avg_output_tokens: Average output tokens per request
            peak_requests_per_minute: Peak RPM during traffic spikes
        
        Provider Limits:
            rpm_limit: Provider's requests per minute limit
            tpm_limit: Provider's tokens per minute limit
        
        Budget Constraints:
            monthly_budget_usd: Maximum monthly spend (USD)
            daily_budget_usd: Maximum daily spend (USD)
            safety_margin_percent: Safety buffer percentage (e.g., 20%)
        
        Calculated Values:
            input_tokens_per_day: Total input tokens per day
            output_tokens_per_day: Total output tokens per day
            total_tokens_per_day: Total tokens per day (input + output)
            daily_cost: Estimated daily API cost (USD)
            monthly_cost: Estimated monthly API cost (USD)
            peak_rpm_with_margin: Peak RPM including safety margin
            peak_tpm_with_margin: Peak TPM including safety margin
    """
    
    # Pricing
    input_price_per_million: float
    output_price_per_million: float
    
    # Usage patterns
    requests_per_day: int
    avg_input_tokens: int
    avg_output_tokens: int
    peak_requests_per_minute: int
    
    # Provider limits
    rpm_limit: int
    tpm_limit: int
    
    # Budget constraints
    monthly_budget_usd: float
    daily_budget_usd: float
    safety_margin_percent: int
    
    # Calculated values (initialized as None, computed later)
    input_tokens_per_day: int = None
    output_tokens_per_day: int = None
    total_tokens_per_day: int = None
    daily_cost: float = None
    monthly_cost: float = None
    peak_rpm_with_margin: int = None
    peak_tpm_with_margin: int = None


def load_configuration() -> FeatureBudget:
    """
    Load all configuration values from the .env file.
    
    Returns:
        FeatureBudget: Configuration object with all loaded values
    
    Raises:
        ValueError: If required environment variables are missing or invalid
        FileNotFoundError: If .env file is not found
    """
    # Load environment variables from .env file
    load_dotenv()
    
    try:
        # Load pricing (convert to float)
        input_price = float(os.getenv('INPUT_PRICE_PER_MILLION', 0))
        output_price = float(os.getenv('OUTPUT_PRICE_PER_MILLION', 0))
        
        # Load usage patterns (convert to int)
        requests_per_day = int(os.getenv('REQUESTS_PER_DAY', 0))
        avg_input_tokens = int(os.getenv('AVG_INPUT_TOKENS', 0))
        avg_output_tokens = int(os.getenv('AVG_OUTPUT_TOKENS', 0))
        peak_rpm = int(os.getenv('PEAK_REQUESTS_PER_MINUTE', 0))
        
        # Load provider limits (convert to int)
        rpm_limit = int(os.getenv('RPM_LIMIT', 0))
        tpm_limit = int(os.getenv('TPM_LIMIT', 0))
        
        # Load budget constraints
        monthly_budget = float(os.getenv('MONTHLY_BUDGET_USD', 0))
        daily_budget = float(os.getenv('DAILY_BUDGET_USD', 0))
        safety_margin = int(os.getenv('SAFETY_MARGIN_PERCENT', 0))
        
        # Validate that all required values are present and positive
        if requests_per_day <= 0:
            raise ValueError("REQUESTS_PER_DAY must be greater than 0")
        if avg_input_tokens < 0 or avg_output_tokens < 0:
            raise ValueError("Token counts cannot be negative")
        if rpm_limit <= 0 or tpm_limit <= 0:
            raise ValueError("Rate limits must be greater than 0")
        if safety_margin < 0 or safety_margin > 100:
            raise ValueError("SAFETY_MARGIN_PERCENT must be between 0 and 100")
        
        # Create and return FeatureBudget object
        return FeatureBudget(
            input_price_per_million=input_price,
            output_price_per_million=output_price,
            requests_per_day=requests_per_day,
            avg_input_tokens=avg_input_tokens,
            avg_output_tokens=avg_output_tokens,
            peak_requests_per_minute=peak_rpm,
            rpm_limit=rpm_limit,
            tpm_limit=tpm_limit,
            monthly_budget_usd=monthly_budget,
            daily_budget_usd=daily_budget,
            safety_margin_percent=safety_margin
        )
    
    except ValueError as e:
        raise ValueError(f"Invalid configuration value: {e}")
    except Exception as e:
        raise Exception(f"Error loading configuration: {e}")


def calculate_token_usage(budget: FeatureBudget) -> None:
    """
    Calculate daily token usage (input, output, and total).
    
    Formula:
        Input tokens/day = Requests per day × Average input tokens per request
        Output tokens/day = Requests per day × Average output tokens per request
        Total tokens/day = Input tokens/day + Output tokens/day
    
    Args:
        budget: FeatureBudget object (modified in place)
    """
    # Calculate input tokens consumed per day
    budget.input_tokens_per_day = budget.requests_per_day * budget.avg_input_tokens
    
    # Calculate output tokens generated per day
    budget.output_tokens_per_day = budget.requests_per_day * budget.avg_output_tokens
    
    # Calculate total tokens per day
    budget.total_tokens_per_day = budget.input_tokens_per_day + budget.output_tokens_per_day


def calculate_costs(budget: FeatureBudget) -> None:
    """
    Calculate estimated daily and monthly API costs.
    
    Formula:
        Daily cost = (Input tokens/day / 1,000,000 × Input price) +
                     (Output tokens/day / 1,000,000 × Output price)
        Monthly cost = Daily cost × 30 days
    
    Args:
        budget: FeatureBudget object (modified in place)
    """
    # Calculate cost for input tokens (tokens / 1 million × price per million)
    input_cost_per_day = (budget.input_tokens_per_day / 1_000_000) * budget.input_price_per_million
    
    # Calculate cost for output tokens
    output_cost_per_day = (budget.output_tokens_per_day / 1_000_000) * budget.output_price_per_million
    
    # Total daily cost
    budget.daily_cost = input_cost_per_day + output_cost_per_day
    
    # Estimate monthly cost (using 30 days)
    budget.monthly_cost = budget.daily_cost * 30


def calculate_peak_capacity(budget: FeatureBudget) -> None:
    """
    Calculate peak capacity with safety margin applied.
    
    Formula:
        Peak RPM with margin = Peak RPM × (1 + Safety margin %)
        Peak TPM with margin = Peak RPM with margin × (Avg input + Avg output tokens)
    
    Args:
        budget: FeatureBudget object (modified in place)
    """
    # Calculate safety margin multiplier (e.g., 20% = 1.20)
    margin_multiplier = 1 + (budget.safety_margin_percent / 100)
    
    # Apply safety margin to peak RPM
    budget.peak_rpm_with_margin = int(budget.peak_requests_per_minute * margin_multiplier)
    
    # Calculate peak TPM: peak RPM × average tokens per request
    tokens_per_request = budget.avg_input_tokens + budget.avg_output_tokens
    budget.peak_tpm_with_margin = budget.peak_rpm_with_margin * tokens_per_request


def check_rate_limits(budget: FeatureBudget) -> Tuple[bool, bool]:
    """
    Check if peak usage fits within provider rate limits.
    
    Args:
        budget: FeatureBudget object with calculated peak values
    
    Returns:
        Tuple[bool, bool]: (rpm_passes, tpm_passes)
            rpm_passes: True if peak RPM is within limit
            tpm_passes: True if peak TPM is within limit
    """
    # Check if peak RPM (with safety margin) is within provider's RPM limit
    rpm_passes = budget.peak_rpm_with_margin <= budget.rpm_limit
    
    # Check if peak TPM (with safety margin) is within provider's TPM limit
    tpm_passes = budget.peak_tpm_with_margin <= budget.tpm_limit
    
    return rpm_passes, tpm_passes


def check_budgets(budget: FeatureBudget) -> Tuple[bool, bool]:
    """
    Check if estimated costs fit within budget constraints.
    
    Args:
        budget: FeatureBudget object with calculated costs
    
    Returns:
        Tuple[bool, bool]: (daily_passes, monthly_passes)
            daily_passes: True if daily cost is within budget
            monthly_passes: True if monthly cost is within budget
    """
    # Check if estimated daily cost is within daily budget
    daily_passes = budget.daily_cost <= budget.daily_budget_usd
    
    # Check if estimated monthly cost is within monthly budget
    monthly_passes = budget.monthly_cost <= budget.monthly_budget_usd
    
    return daily_passes, monthly_passes


def format_number(num: float, decimal_places: int = 2) -> str:
    """
    Format numbers with thousand separators for readability.
    
    Args:
        num: Number to format
        decimal_places: Number of decimal places (default: 2)
    
    Returns:
        str: Formatted number string
    """
    if isinstance(num, int) or num == int(num):
        # Format as integer with commas
        return f"{int(num):,}"
    else:
        # Format as float with specified decimal places
        return f"{num:,.{decimal_places}f}"


def print_status(label: str, passes: bool) -> None:
    """
    Print a status indicator (PASS or REVIEW) with color coding.
    
    Args:
        label: Description of what is being checked
        passes: True for PASS, False for REVIEW
    """
    status = "✓ PASS" if passes else "⚠ REVIEW"
    print(f"   {label:<45} {status}")


def generate_report(budget: FeatureBudget) -> str:
    """
    Generate a comprehensive TOKEN ECONOMICS REPORT.
    
    Args:
        budget: FeatureBudget object with all calculated values
    
    Returns:
        str: Final recommendation ("WITHIN" or "REVISE")
    """
    # Perform all checks
    rpm_passes, tpm_passes = check_rate_limits(budget)
    daily_budget_passes, monthly_budget_passes = check_budgets(budget)
    
    # Determine overall recommendation
    all_checks_pass = rpm_passes and tpm_passes and daily_budget_passes and monthly_budget_passes
    recommendation = "WITHIN" if all_checks_pass else "REVISE"
    
    # Print report header
    print("\n" + "=" * 80)
    print(" TOKEN ECONOMICS REPORT ".center(80, "="))
    print("=" * 80)
    
    # Section 1: Configuration Summary
    print("\n📋 CONFIGURATION SUMMARY")
    print("-" * 80)
    print(f"   Pricing:")
    print(f"     • Input:  ${budget.input_price_per_million} per million tokens")
    print(f"     • Output: ${budget.output_price_per_million} per million tokens")
    print(f"\n   Usage Pattern:")
    print(f"     • Daily requests: {format_number(budget.requests_per_day)}")
    print(f"     • Avg input tokens per request: {format_number(budget.avg_input_tokens)}")
    print(f"     • Avg output tokens per request: {format_number(budget.avg_output_tokens)}")
    print(f"     • Peak requests per minute: {format_number(budget.peak_requests_per_minute)}")
    print(f"\n   Provider Limits:")
    print(f"     • RPM limit: {format_number(budget.rpm_limit)}")
    print(f"     • TPM limit: {format_number(budget.tpm_limit)}")
    print(f"\n   Budget Constraints:")
    print(f"     • Daily budget: ${format_number(budget.daily_budget_usd)}")
    print(f"     • Monthly budget: ${format_number(budget.monthly_budget_usd)}")
    print(f"     • Safety margin: {budget.safety_margin_percent}%")
    
    # Section 2: Calculated Estimates
    print("\n\n📊 CALCULATED ESTIMATES")
    print("-" * 80)
    print(f"   Token Usage:")
    print(f"     • Input tokens/day:  {format_number(budget.input_tokens_per_day):>15}")
    print(f"     • Output tokens/day: {format_number(budget.output_tokens_per_day):>15}")
    print(f"     • Total tokens/day:  {format_number(budget.total_tokens_per_day):>15}")
    print(f"\n   Cost Estimates:")
    print(f"     • Daily cost:   ${format_number(budget.daily_cost):>10}")
    print(f"     • Monthly cost: ${format_number(budget.monthly_cost):>10} (30 days)")
    print(f"\n   Peak Capacity (with {budget.safety_margin_percent}% safety margin):")
    print(f"     • Peak RPM: {format_number(budget.peak_rpm_with_margin)}")
    print(f"     • Peak TPM: {format_number(budget.peak_tpm_with_margin)}")
    
    # Section 3: Feasibility Checks
    print("\n\n✓ FEASIBILITY CHECKS")
    print("-" * 80)
    print_status(f"RPM Limit ({format_number(budget.peak_rpm_with_margin)} ≤ {format_number(budget.rpm_limit)})", rpm_passes)
    print_status(f"TPM Limit ({format_number(budget.peak_tpm_with_margin)} ≤ {format_number(budget.tpm_limit)})", tpm_passes)
    print_status(f"Daily Budget (${format_number(budget.daily_cost)} ≤ ${format_number(budget.daily_budget_usd)})", daily_budget_passes)
    print_status(f"Monthly Budget (${format_number(budget.monthly_cost)} ≤ ${format_number(budget.monthly_budget_usd)})", monthly_budget_passes)
    
    # Section 4: Final Recommendation
    print("\n\n🎯 RECOMMENDATION")
    print("-" * 80)
    if recommendation == "WITHIN":
        print("   ✓ Feature is WITHIN configured planning limits.")
        print("   → Proceed with implementation planning.")
    else:
        print("   ⚠ Feature requires review before build.")
        print("   → REVISE assumptions, limits, or design before build.")
        print("\n   Issues to address:")
        if not rpm_passes:
            print(f"     • Peak RPM ({format_number(budget.peak_rpm_with_margin)}) exceeds limit ({format_number(budget.rpm_limit)})")
        if not tpm_passes:
            print(f"     • Peak TPM ({format_number(budget.peak_tpm_with_margin)}) exceeds limit ({format_number(budget.tpm_limit)})")
        if not daily_budget_passes:
            print(f"     • Daily cost (${format_number(budget.daily_cost)}) exceeds budget (${format_number(budget.daily_budget_usd)})")
        if not monthly_budget_passes:
            print(f"     • Monthly cost (${format_number(budget.monthly_cost)}) exceeds budget (${format_number(budget.monthly_budget_usd)})")
    
    print("\n" + "=" * 80)
    print()
    
    return recommendation


def main():
    """
    Main function to run the Token Economics budget calculator.
    """
    try:
        print("\n🔧 Loading configuration from .env file...")
        
        # Step 1: Load configuration from .env
        budget = load_configuration()
        print("✓ Configuration loaded successfully")
        
        # Step 2: Calculate token usage
        calculate_token_usage(budget)
        
        # Step 3: Calculate costs
        calculate_costs(budget)
        
        # Step 4: Calculate peak capacity with safety margin
        calculate_peak_capacity(budget)
        
        # Step 5: Generate and display report
        recommendation = generate_report(budget)
        
        # Return exit code based on recommendation
        # 0 = success (WITHIN limits), 1 = review needed (REVISE)
        exit_code = 0 if recommendation == "WITHIN" else 1
        return exit_code
        
    except FileNotFoundError:
        print("\n❌ Error: .env file not found")
        print("   Please create a .env file with required configuration values.")
        return 1
        
    except ValueError as e:
        print(f"\n❌ Configuration Error: {e}")
        print("   Please check your .env file for valid values.")
        return 1
        
    except Exception as e:
        print(f"\n❌ Unexpected Error: {e}")
        return 1


if __name__ == "__main__":
    exit_code = main()
    exit(exit_code)
