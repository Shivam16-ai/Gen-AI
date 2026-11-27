# Quick Start Guide

## For Absolute Beginners

### Step 1: Install Required Packages

**Option A - Using the install script (Easiest):**

Double-click `install.bat` and wait for it to complete.

**Option B - Manual installation:**

Open PowerShell in this folder and run:

```powershell
pip install transformers sentencepiece torch
```

### Step 2: Run the Program

After installation completes, run:

```powershell
python tokenizer_comparison.py
```

### First Run Notes

⏳ **First run will take 2-5 minutes** because it needs to:
1. Download 3 pretrained models (~1-2 GB total)
2. Cache them locally

⚡ **Subsequent runs will be instant** (uses cached models)

## What You'll See

The program will show you:

1. ✅ Tokenizer loading status
2. 📝 Detailed tokenization for each language
3. 📊 Comparison table
4. 🎯 Conclusions and insights

## Troubleshooting

### "No module named 'transformers'"

Run the installation step again:
```powershell
pip install transformers sentencepiece torch
```

### "Failed to load tokenizers"

- Check your internet connection
- Try running as administrator
- Verify Python 3.10+ is installed: `python --version`

### Need Help?

Check the full README.md for detailed troubleshooting.

---

**Ready to start? Run:** `python tokenizer_comparison.py`
