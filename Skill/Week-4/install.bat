@echo off
echo ========================================
echo Installing Tokenizer Comparison Project
echo ========================================
echo.

echo Upgrading pip...
python -m pip install --upgrade pip

echo.
echo Installing required packages...
echo This may take 5-10 minutes on first run.
echo.

pip install transformers sentencepiece torch

echo.
echo ========================================
echo Installation Complete!
echo ========================================
echo.
echo You can now run: python tokenizer_comparison.py
echo.
pause
