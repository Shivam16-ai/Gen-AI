# WEEK 5 – Token Economics: Cost and Rate-Limit Budgeting

A Python tool for estimating LLM token consumption, API costs, and rate-limit feasibility **before** building an AI feature.

## 📋 Project Overview

This project helps you answer critical questions before building LLM-powered features:

- **Will this feature exceed our API budget?**
- **Can our rate limits handle peak traffic?**
- **What happens if usage doubles?**
- **Should we optimize prompts or choose a different model?**

**No actual LLM API calls are made.** This is a pre-build budgeting simulator that uses configuration values to project costs and capacity requirements.

---

## 🎯 Key Features

✅ **Token Usage Estimation** - Calculate daily and monthly token consumption  
✅ **Cost Projection** - Estimate API costs based on provider pricing  
✅ **Rate Limit Validation** - Check RPM/TPM capacity with safety margins  
✅ **Budget Compliance** - Verify daily and monthly budget constraints  
✅ **What-If Analysis** - Test different scenarios by changing configuration  
✅ **Automated Testing** - 4 unit tests to verify calculation accuracy  

---

## 🛠️ Requirements

- **Python 3.10 or later**
- **Windows 11** (or any OS with Python support)
- **VS Code** (recommended)

---

## 📦 Installation

### Step 1: Verify Python Version

```powershell
python --version
```

Ensure it shows Python 3.10 or later.

### Step 2: Navigate to Project Folder

```powershell
cd "C:\Users\st505\OneDrive\Desktop\GEN-AI\Skill\TokenEconomics"
```

### Step 3: Install Dependencies

```powershell
pip install -r requirements.txt
```

This installs `python-dotenv` for environment variable management.

---

## 🚀 Usage

### Running the Budget Calculator

```powershell
python budget.py
```

### Expected Output

```
🔧 Loading configuration from .env file...
✓ Configuration loaded successfully

================================================================================
=============================== TOKEN ECONOMICS REPORT =========================
================================================================================

📋 CONFIGURATION SUMMARY
--------------------------------------------------------------------------------
   Pricing:
     • Input:  $0.30 per million tokens
     • Output: $1.20 per million tokens

   Usage Pattern:
     • Daily requests: 2,000
     • Avg input tokens per request: 1,200
     • Avg output tokens per request: 300
     • Peak requests per minute: 30

   Provider Limits:
     • RPM limit: 60
     • TPM limit: 100,000

   Budget Constraints:
     • Daily budget: $2.00
     • Monthly budget: $50.00
     • Safety margin: 20%


📊 CALCULATED ESTIMATES
--------------------------------------------------------------------------------
   Token Usage:
     • Input tokens/day:      2,400,000
     • Output tokens/day:       600,000
     • Total tokens/day:      3,000,000

   Cost Estimates:
     • Daily cost:   $      1.44
     • Monthly cost: $     43.20 (30 days)

   Peak Capacity (with 20% safety margin):
     • Peak RPM: 36
     • Peak TPM: 54,000


✓ FEASIBILITY CHECKS
--------------------------------------------------------------------------------
   RPM Limit (36 ≤ 60)                           ✓ PASS
   TPM Limit (54,000 ≤ 100,000)                  ✓ PASS
   Daily Budget ($1.44 ≤ $2.00)                  ✓ PASS
   Monthly Budget ($43.20 ≤ $50.00)              ✓ PASS


🎯 RECOMMENDATION
--------------------------------------------------------------------------------
   ✓ Feature is WITHIN configured planning limits.
   → Proceed with implementation planning.

================================================================================
```

---

## 🧪 Running Tests

### Run All Tests

```powershell
python -m unittest test_budget.py -v
```

### Expected Test Output

```
test_capacity_passes (__main__.TestBudgetCalculations)
Test 2: Verify that baseline configuration passes all checks. ... ok
test_cost_estimate (__main__.TestBudgetCalculations)
Test 1: Verify cost calculation accuracy. ... ok
test_monthly_budget_fails (__main__.TestBudgetCalculations)
Test 4: Verify monthly budget detection when exceeded. ... ok
test_rpm_limit_fails (__main__.TestBudgetCalculations)
Test 3: Verify RPM limit detection when exceeded. ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.002s

OK
```

All 4 tests must pass ✓

---

## ⚙️ Configuration

All settings are in the `.env` file. Modify values to simulate different scenarios.

### Configuration Parameters

```env
# Pricing (USD per million tokens)
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20

# Expected usage patterns
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30

# Provider rate limits
RPM_LIMIT=60
TPM_LIMIT=100000

# Budget constraints (USD)
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

---

## 📊 Sample Calculations

Using the default configuration:

### Token Usage

| Metric | Calculation | Result |
|--------|-------------|--------|
| **Input tokens/day** | 2,000 requests × 1,200 tokens | 2,400,000 |
| **Output tokens/day** | 2,000 requests × 300 tokens | 600,000 |
| **Total tokens/day** | 2,400,000 + 600,000 | 3,000,000 |

### Cost Estimates

| Metric | Calculation | Result |
|--------|-------------|--------|
| **Input cost/day** | (2,400,000 ÷ 1,000,000) × $0.30 | $0.72 |
| **Output cost/day** | (600,000 ÷ 1,000,000) × $1.20 | $0.72 |
| **Daily cost** | $0.72 + $0.72 | **$1.44** |
| **Monthly cost** | $1.44 × 30 days | **$43.20** |

### Peak Capacity (with 20% safety margin)

| Metric | Calculation | Result |
|--------|-------------|--------|
| **Peak RPM** | 30 × 1.20 | 36 |
| **Peak TPM** | 36 × (1,200 + 300) | 54,000 |

### Feasibility Checks

| Check | Comparison | Status |
|-------|------------|--------|
| **RPM Limit** | 36 ≤ 60 | ✓ PASS |
| **TPM Limit** | 54,000 ≤ 100,000 | ✓ PASS |
| **Daily Budget** | $1.44 ≤ $2.00 | ✓ PASS |
| **Monthly Budget** | $43.20 ≤ $50.00 | ✓ PASS |

**Recommendation:** ✓ WITHIN configured planning limits

---

## 🔬 What-If Analysis Scenarios

Change `.env` values to test different scenarios:

### Scenario 1: Increased Traffic (2x)

```env
REQUESTS_PER_DAY=4000  # Doubled from 2000
```

**Expected Impact:**
- Daily cost: $2.88 (exceeds $2.00 budget) ⚠️
- Monthly cost: $86.40 (exceeds $50.00 budget) ⚠️
- Recommendation: REVISE

### Scenario 2: Longer Prompts

```env
AVG_INPUT_TOKENS=2500  # Increased from 1200
```

**Expected Impact:**
- Input tokens/day: 5,000,000
- Daily cost: $2.22 (exceeds budget) ⚠️
- Recommendation: REVISE

### Scenario 3: Traffic Spike

```env
PEAK_REQUESTS_PER_MINUTE=55  # Increased from 30
```

**Expected Impact:**
- Peak RPM with margin: 66 (exceeds 60 limit) ⚠️
- Recommendation: REVISE

### Scenario 4: Optimize Prompts (Reduce Tokens)

```env
AVG_INPUT_TOKENS=800   # Reduced from 1200
AVG_OUTPUT_TOKENS=200  # Reduced from 300
```

**Expected Impact:**
- Daily cost: $0.96 (within budget) ✓
- Monthly cost: $28.80 (within budget) ✓
- Recommendation: WITHIN

### Scenario 5: Higher Model Pricing

```env
INPUT_PRICE_PER_MILLION=3.00   # 10x increase
OUTPUT_PRICE_PER_MILLION=15.00 # 10x increase
```

**Expected Impact:**
- Daily cost: $14.40 (far exceeds budget) ⚠️
- Recommendation: REVISE

---

## 📁 Project Structure

```
TokenEconomics/
│
├── budget.py              # Main budget calculator
├── test_budget.py         # Unit tests (4 tests)
├── requirements.txt       # Python dependencies
├── .env                   # Configuration file
└── README.md              # This file
```

---

## 🎓 Key Concepts

### 1. Token Economics

Understanding token costs is critical for LLM feature planning:

- **Input tokens:** User prompts, context, system messages
- **Output tokens:** Model-generated responses
- **Different pricing:** Output tokens typically cost 2-5x more than input

### 2. Rate Limits

LLM providers impose rate limits to manage capacity:

- **RPM (Requests Per Minute):** Maximum API calls per minute
- **TPM (Tokens Per Minute):** Maximum tokens processed per minute
- **Safety margin:** Buffer (e.g., 20%) to handle unexpected spikes

### 3. Budget Planning

Before building LLM features, establish:

- **Daily budget:** Maximum daily spend
- **Monthly budget:** Maximum monthly spend
- **Safety margin:** Buffer for usage variance

### 4. Capacity Planning

Ensure your feature design fits within:

- **Provider limits:** RPM and TPM constraints
- **Budget constraints:** Daily and monthly caps
- **Peak capacity:** Traffic spikes and usage patterns

---

## 🧪 Test Cases Explained

### Test 1: `test_cost_estimate`

Verifies that cost calculations are mathematically accurate:

- Token usage formulas
- Cost projection formulas
- Daily and monthly estimates

### Test 2: `test_capacity_passes`

Confirms that the baseline configuration passes all checks:

- Rate limits are respected
- Budgets are not exceeded
- Recommendation is WITHIN

### Test 3: `test_rpm_limit_fails`

Tests detection of RPM limit violations:

- Simulates traffic spike (55 RPM → 66 with margin)
- Verifies that RPM check fails
- Recommendation changes to REVISE

### Test 4: `test_monthly_budget_fails`

Tests detection of budget overruns:

- Increases daily requests (2000 → 5000)
- Verifies monthly cost exceeds budget
- Recommendation changes to REVISE

---

## 🛠️ Troubleshooting

### Issue: "No module named 'dotenv'"

**Solution:**
```powershell
pip install python-dotenv
```

### Issue: ".env file not found"

**Solution:**  
Ensure `.env` exists in the same folder as `budget.py`. Create it if missing.

### Issue: "Invalid configuration value"

**Solution:**  
Check that all values in `.env` are:
- Numbers (not text)
- Positive (except safety margin can be 0)
- Properly formatted (no quotes around numbers)

### Issue: Tests fail

**Solution:**
1. Ensure `.env` has the default values
2. Run tests again: `python -m unittest test_budget.py -v`
3. Check error messages for specific failures

---

## 📚 Learning Objectives

After completing this project, you will understand:

✅ How to estimate LLM token consumption  
✅ How to calculate API costs before building  
✅ How rate limits (RPM/TPM) affect feature design  
✅ How to validate budgets and capacity constraints  
✅ How to perform what-if analysis for different scenarios  
✅ How to write unit tests for business logic  
✅ How to use environment variables for configuration  

---

## 🎯 Real-World Application

This tool helps you make informed decisions:

**Before building:**
- "Can we afford 10,000 daily summarization requests?"
- "Will our free tier handle customer support chatbot traffic?"
- "Should we use GPT-4 or Claude for this use case?"

**During planning:**
- "What if traffic grows 5x?"
- "Should we optimize prompt length?"
- "Do we need to upgrade our API tier?"

**After launch:**
- "Compare projected vs. actual costs"
- "Identify optimization opportunities"
- "Plan capacity for feature expansions"

---

## 🚀 Next Steps

1. ✅ Run the budget calculator with default config
2. ✅ Run all 4 unit tests
3. ✅ Modify `.env` to test different scenarios
4. ✅ Compare recommendations (WITHIN vs. REVISE)
5. ✅ Document findings for your use case

---

## 📝 Notes

- **No actual API calls:** This is a planning tool, not an LLM client
- **Dynamic calculations:** All results computed from `.env`, no hardcoded values
- **What-if friendly:** Change configuration and re-run instantly
- **Production-ready:** Use this approach before building real LLM features

---

## 📄 License

This project is open source and available for educational use.

---

## 👨‍💻 Author

Token Economics Project  
Created for WEEK 5 practical assignment

---

**Ready to start?**

```powershell
# Install dependencies
pip install -r requirements.txt

# Run the calculator
python budget.py

# Run tests
python -m unittest test_budget.py -v
```

**Happy budgeting! 💰**
