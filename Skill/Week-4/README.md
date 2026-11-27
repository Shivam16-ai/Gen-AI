# Tokenizer Comparison Project

A comprehensive Python project comparing three popular tokenization algorithms (BPE, WordPiece, and SentencePiece) across three languages: English, Telugu, and Hindi.

## 📋 Overview

This project demonstrates how different tokenization algorithms handle various scripts and languages. It compares:

- **BPE (Byte Pair Encoding)** - GPT-2 tokenizer
- **WordPiece** - Multilingual BERT tokenizer  
- **SentencePiece** - XLM-RoBERTa tokenizer

Tested on three languages:
- **English** (Latin script)
- **Telugu** (Telugu script)
- **Hindi** (Devanagari script)

## 🔧 Requirements

- Python 3.10 or later
- Windows 11 (or any OS with Python support)
- Internet connection (for downloading pretrained models on first run)
- 2-3 GB of free disk space (for model files)

## 📦 Installation

### Step 1: Verify Python Version

Open PowerShell or Command Prompt and check your Python version:

```powershell
python --version
```

Ensure it shows Python 3.10 or later.

### Step 2: Create Virtual Environment (Recommended)

Navigate to the project folder and create a virtual environment:

```powershell
cd "C:\Users\st505\OneDrive\Desktop\GEN-AI\Skill\tokenization"
python -m venv venv
```

Activate the virtual environment:

**PowerShell:**
```powershell
.\venv\Scripts\Activate.ps1
```

**Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

### Step 3: Install Dependencies

Install all required packages:

```powershell
pip install -r requirements.txt
```

This will install:
- `transformers` - Hugging Face tokenizers library
- `sentencepiece` - Required for XLM-RoBERTa
- `torch` - PyTorch backend

**Note:** First-time installation may take 5-10 minutes depending on your internet speed.

## 🚀 Usage

### Running the Program

Simply run:

```powershell
python tokenizer_comparison.py
```

### First Run

On the first run, the program will:
1. Download three pretrained tokenizer models (~1-2 GB total)
2. Cache them locally in `~/.cache/huggingface/`
3. Run the comparison

Subsequent runs will use cached models and execute instantly.

### Expected Output

The program will display:

1. **Loading Status** - Shows which tokenizers are being loaded
2. **Tokenization Results** - For each language and tokenizer:
   - Original sentence
   - Token pieces (subwords)
   - Token IDs (numerical representation)
   - Total token count
3. **Comparison Table** - Side-by-side token counts
4. **Conclusions** - Analysis of which tokenizer works best for each language

## 📊 Sample Output Structure

```
================================================================================
LOADING TOKENIZERS
================================================================================

Loading BPE (GPT-2) (gpt2)... ✓ Success
Loading WordPiece (mBERT) (bert-base-multilingual-cased)... ✓ Success
Loading SentencePiece (XLM-R) (xlm-roberta-base)... ✓ Success

All tokenizers loaded successfully!

================================================================================
TOKENIZATION RESULTS
================================================================================

================================================================================
LANGUAGE: ENGLISH
================================================================================

Language: English
Tokenizer: BPE (GPT-2)
Original: Artificial intelligence is changing the world.

Token Pieces:
  ['Art', 'ificial', ' intelligence', ' is', ' changing', ' the', ' world', '.']

Token IDs:
  [3163, 9542, 4430, 318, 5609, 262, 995, 13]

Total Token Count: 8
--------------------------------------------------------------------------------

[... continued for all languages and tokenizers ...]

================================================================================
COMPARISON TABLE
================================================================================

Language                        BPE         WordPiece    SentencePiece
--------------------------------------------------------------------------------
English                           8                 7                7
Telugu                           45                14               13
Hindi                            32                11               10

================================================================================
CONCLUSIONS
================================================================================

[... detailed analysis based on actual results ...]
```

## 🛠️ Troubleshooting

### Issue: "No module named 'transformers'"

**Solution:** Install dependencies:
```powershell
pip install -r requirements.txt
```

### Issue: "Failed to load tokenizers"

**Solutions:**
1. Check your internet connection
2. Verify pip packages are installed correctly
3. Try running with administrator privileges
4. Clear Hugging Face cache and retry:
   ```powershell
   Remove-Item -Recurse -Force ~\.cache\huggingface
   ```

### Issue: SSL Certificate Error

**Solution:** Update pip and certifi:
```powershell
python -m pip install --upgrade pip certifi
```

### Issue: Models downloading slowly

**Note:** Model downloads can take time on first run. The three models total approximately 1-2 GB. Be patient during first execution.

## 📁 Project Structure

```
tokenization/
│
├── tokenizer_comparison.py    # Main program file
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── venv/                       # Virtual environment (created by you)
```

## 🧪 Test Sentences

The program uses these exact sentences:

**English:**  
Artificial intelligence is changing the world.

**Telugu:**  
కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది.

**Hindi:**  
कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।

All sentences convey the same meaning: "Artificial intelligence is changing the world."

## 🎓 Learning Objectives

After running this project, you will understand:

1. How different tokenization algorithms work
2. Why multilingual models handle non-Latin scripts better
3. The trade-offs between different tokenization strategies
4. How to use Hugging Face Transformers library
5. Practical differences in token counts across languages

## 📚 Additional Resources

- [Hugging Face Transformers Documentation](https://huggingface.co/docs/transformers)
- [Tokenizers Explained](https://huggingface.co/docs/transformers/tokenizer_summary)
- [BPE Paper](https://arxiv.org/abs/1508.07909)
- [WordPiece Explanation](https://paperswithcode.com/method/wordpiece)
- [SentencePiece Paper](https://arxiv.org/abs/1808.06226)

## 👨‍💻 Author

Tokenization Comparison Demo Project  
Created for educational purposes

## 📄 License

This project is open source and available for educational use.

## 🤝 Contributing

This is a learning project. Feel free to modify and experiment with:
- Adding more languages
- Testing different models
- Adding visualization features
- Comparing encoding/decoding speeds

## ⚠️ Notes

- **First run requires internet** to download models
- **Disk space:** Ensure 2-3 GB free space for model files
- **Performance:** Initial model loading takes 30-60 seconds
- **Privacy:** All processing happens locally; no data is sent to external servers after models are downloaded

## 🔄 Updates

**Version 1.0** (Current)
- Initial release
- Three tokenizers supported
- Three languages compared
- Full error handling

---

**Happy Learning! 🚀**

For questions or issues, please review the troubleshooting section above.
