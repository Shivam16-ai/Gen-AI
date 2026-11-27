# Quick Start Guide

## 🚀 Get Started in 3 Steps

### Step 1: Install Dependencies

```powershell
pip install -r requirements.txt
```

### Step 2: Run the Budget Calculator

```powershell
python budget.py
```

### Step 3: Run Tests

```powershell
python -m unittest test_budget.py -v
```

---

## 📊 Expected Results (Default Configuration)

### Token Usage:
- Input tokens/day: **2,400,000**
- Output tokens/day: **600,000**
- Total tokens/day: **3,000,000**

### Cost Estimates:
- Daily cost: **$1.44**
- Monthly cost: **$43.20** (30 days)

### Peak Capacity (with 20% safety margin):
- Peak RPM: **36**
- Peak TPM: **54,000**

### Feasibility Checks:
- ✓ RPM Limit (36 ≤ 60) - **PASS**
- ✓ TPM Limit (54,000 ≤ 100,000) - **PASS**
- ✓ Daily Budget ($1.44 ≤ $2.00) - **PASS**
- ✓ Monthly Budget ($43.20 ≤ $50.00) - **PASS**

### Recommendation:
**✓ WITHIN configured planning limits**

---

## 🔬 Try a What-If Scenario

### Scenario: Double the Traffic

1. Open `.env` file
2. Change `REQUESTS_PER_DAY=2000` to `REQUESTS_PER_DAY=4000`
3. Save the file
4. Run: `python budget.py`

**Expected Result:**
- Daily cost: $2.88 (exceeds $2.00 budget)
- Monthly cost: $86.40 (exceeds $50.00 budget)
- Recommendation: **⚠ REVISE**

---

## ✅ All Tests Should Pass

When you run tests, you should see:

```
test_capacity_passes ... ok
test_cost_estimate ... ok
test_monthly_budget_fails ... ok
test_rpm_limit_fails ... ok

Ran 4 tests in 0.003s

OK
```

---

## 📁 Project Files

| File | Purpose |
|------|---------|
| `budget.py` | Main calculator program |
| `test_budget.py` | Unit tests (4 required tests) |
| `.env` | Configuration values |
| `requirements.txt` | Python dependencies |
| `README.md` | Full documentation |
| `QUICKSTART.md` | This file |

---

## 🎯 Next Steps

1. ✅ Run the calculator with default settings
2. ✅ Verify all tests pass
3. ✅ Modify `.env` to test different scenarios
4. ✅ Observe how recommendations change

---

**Need more details?** See `README.md` for complete documentation.
