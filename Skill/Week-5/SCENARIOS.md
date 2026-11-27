# What-If Analysis Scenarios

This document provides ready-to-test scenarios for token economics analysis.

---

## 📋 How to Use

1. Open `.env` file
2. Copy-paste the scenario configuration
3. Save the file
4. Run: `python budget.py`
5. Observe the results and recommendation

---

## ✅ Scenario 1: Baseline (Default)

**Use Case:** Small-scale chatbot for customer support

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Daily cost: $1.44
- Monthly cost: $43.20
- Peak RPM: 36
- Peak TPM: 54,000
- **Recommendation: ✓ WITHIN**

---

## ⚠️ Scenario 2: Traffic Spike

**Use Case:** Product launch causes 2x traffic increase

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=4000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Daily cost: $2.88 (exceeds $2.00)
- Monthly cost: $86.40 (exceeds $50.00)
- **Recommendation: ⚠ REVISE**

**What to do:**
- Increase budget limits
- Reduce requests per day
- Optimize token usage

---

## ⚠️ Scenario 3: Longer Prompts

**Use Case:** Added detailed context to prompts

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=2500
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Input tokens/day: 5,000,000
- Daily cost: $2.22 (exceeds $2.00)
- Monthly cost: $66.60 (exceeds $50.00)
- **Recommendation: ⚠ REVISE**

**What to do:**
- Reduce prompt length
- Remove unnecessary context
- Increase budget

---

## ⚠️ Scenario 4: Peak RPM Violation

**Use Case:** Traffic concentrated in short time windows

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=55
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Peak RPM with margin: 66 (exceeds 60)
- **Recommendation: ⚠ REVISE**

**What to do:**
- Upgrade API tier for higher RPM
- Implement request queueing
- Reduce safety margin (risky)

---

## ⚠️ Scenario 5: Premium Model Pricing

**Use Case:** Switched to GPT-4 or Claude Opus

```env
INPUT_PRICE_PER_MILLION=3.00
OUTPUT_PRICE_PER_MILLION=15.00
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Daily cost: $14.40 (far exceeds $2.00)
- Monthly cost: $432.00 (far exceeds $50.00)
- **Recommendation: ⚠ REVISE**

**What to do:**
- Increase budget significantly
- Use cheaper model for some requests
- Reduce request volume

---

## ✅ Scenario 6: Optimized Prompts

**Use Case:** Reduced token usage through prompt engineering

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=800
AVG_OUTPUT_TOKENS=200
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Daily cost: $0.96 (within $2.00)
- Monthly cost: $28.80 (within $50.00)
- **Recommendation: ✓ WITHIN**

**Benefits:**
- 33% cost reduction
- More headroom for growth

---

## ✅ Scenario 7: Higher Budget, More Features

**Use Case:** Enterprise plan with increased budget

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=10000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=100
RPM_LIMIT=200
TPM_LIMIT=500000
MONTHLY_BUDGET_USD=300
DAILY_BUDGET_USD=10
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Daily cost: $7.20 (within $10.00)
- Monthly cost: $216.00 (within $300.00)
- Peak RPM: 120 (within 200)
- Peak TPM: 180,000 (within 500,000)
- **Recommendation: ✓ WITHIN**

---

## ⚠️ Scenario 8: TPM Limit Violation

**Use Case:** Very long responses (e.g., document generation)

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=3000
PEAK_REQUESTS_PER_MINUTE=30
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=100
DAILY_BUDGET_USD=5
SAFETY_MARGIN_PERCENT=20
```

**Expected Results:**
- Peak TPM: 151,200 (exceeds 100,000)
- Daily cost: $7.92 (exceeds $5.00)
- **Recommendation: ⚠ REVISE**

**What to do:**
- Upgrade to higher TPM tier
- Reduce output token length
- Split long documents into chunks

---

## ✅ Scenario 9: Aggressive Safety Margin

**Use Case:** High reliability requirement, 50% buffer

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=20
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=50
```

**Expected Results:**
- Peak RPM with 50% margin: 30 (within 60)
- Peak TPM with 50% margin: 45,000 (within 100,000)
- Daily cost: $1.44 (within $2.00)
- **Recommendation: ✓ WITHIN**

**Benefits:**
- Extra cushion for unexpected spikes
- More reliable service

---

## ⚠️ Scenario 10: No Safety Margin (Risky)

**Use Case:** Tight budget, no buffer

```env
INPUT_PRICE_PER_MILLION=0.30
OUTPUT_PRICE_PER_MILLION=1.20
REQUESTS_PER_DAY=2000
AVG_INPUT_TOKENS=1200
AVG_OUTPUT_TOKENS=300
PEAK_REQUESTS_PER_MINUTE=55
RPM_LIMIT=60
TPM_LIMIT=100000
MONTHLY_BUDGET_USD=50
DAILY_BUDGET_USD=2
SAFETY_MARGIN_PERCENT=0
```

**Expected Results:**
- Peak RPM: 55 (within 60, but no buffer)
- Peak TPM: 82,500 (within 100,000)
- **Recommendation: ✓ WITHIN (but risky!)**

**Warning:**
- Any spike will cause rate limit errors
- Not recommended for production

---

## 🎯 Analysis Tips

### Cost Optimization:
1. Reduce `AVG_INPUT_TOKENS` (prompt engineering)
2. Reduce `AVG_OUTPUT_TOKENS` (max_tokens parameter)
3. Use cheaper models when appropriate

### Capacity Optimization:
1. Implement request queueing
2. Upgrade API tier for higher limits
3. Distribute load across time
4. Use caching to reduce requests

### Budget Planning:
1. Add 20-30% safety margin
2. Monitor actual usage vs. projections
3. Set alerts for 80% budget consumption
4. Plan for seasonal traffic spikes

---

**Try these scenarios to understand how different factors affect your LLM feature economics!**
