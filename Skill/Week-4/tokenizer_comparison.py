"""
Tokenizer Comparison Project
Compares BPE, WordPiece, and SentencePiece tokenizers on English, Telugu, and Hindi text.

Author: Tokenization Comparison Demo
Python Version: 3.10+
"""

import sys
from typing import Dict, List, Tuple
from transformers import AutoTokenizer
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')


class TokenizerComparator:
    """
    A class to compare different tokenization algorithms across multiple languages.
    """
    
    def __init__(self):
        """Initialize the tokenizer comparator with model names and test sentences."""
        
        # Define the three tokenizer models
        self.models = {
            'BPE (GPT-2)': 'gpt2',
            'WordPiece (mBERT)': 'bert-base-multilingual-cased',
            'SentencePiece (XLM-R)': 'xlm-roberta-base'
        }
        
        # Define test sentences in three languages
        self.test_sentences = {
            'English': 'Artificial intelligence is changing the world.',
            'Telugu': 'కృత్రిమ మేధస్సు ప్రపంచాన్ని మారుస్తోంది.',
            'Hindi': 'कृत्रिम बुद्धिमत्ता दुनिया को बदल रही है।'
        }
        
        # Store loaded tokenizers
        self.tokenizers = {}
        
        # Store results for comparison table
        self.results = {}
    
    def load_tokenizers(self) -> bool:
        """
        Load all three tokenizers from Hugging Face.
        
        Returns:
            bool: True if all tokenizers loaded successfully, False otherwise
        """
        print("=" * 80)
        print("LOADING TOKENIZERS")
        print("=" * 80)
        print()
        
        for name, model_name in self.models.items():
            try:
                print(f"Loading {name} ({model_name})...", end=" ")
                
                # Load tokenizer from Hugging Face
                tokenizer = AutoTokenizer.from_pretrained(
                    model_name,
                    use_fast=True  # Use fast tokenizers when available
                )
                
                self.tokenizers[name] = tokenizer
                print("✓ Success")
                
            except Exception as e:
                print(f"✗ Failed")
                print(f"Error: {str(e)}")
                print("\nPlease check your internet connection and try again.")
                return False
        
        print()
        print("All tokenizers loaded successfully!")
        print()
        return True
    
    def tokenize_text(self, tokenizer, text: str) -> Tuple[List[str], List[int], int]:
        """
        Tokenize a given text using the specified tokenizer.
        
        Args:
            tokenizer: The tokenizer instance
            text: The input text to tokenize
        
        Returns:
            Tuple containing:
                - List of token strings
                - List of token IDs
                - Total token count
        """
        # Encode the text to get token IDs
        token_ids = tokenizer.encode(text, add_special_tokens=False)
        
        # Convert token IDs back to token strings
        tokens = tokenizer.convert_ids_to_tokens(token_ids)
        
        # Count total tokens
        token_count = len(token_ids)
        
        return tokens, token_ids, token_count
    
    def display_tokenization_result(self, language: str, tokenizer_name: str, 
                                   text: str, tokens: List[str], 
                                   token_ids: List[int], token_count: int):
        """
        Display the tokenization results in a formatted manner.
        
        Args:
            language: The language of the text
            tokenizer_name: Name of the tokenizer used
            text: Original input text
            tokens: List of token strings
            token_ids: List of token IDs
            token_count: Total number of tokens
        """
        print(f"Language: {language}")
        print(f"Tokenizer: {tokenizer_name}")
        print(f"Original: {text}")
        print()
        
        print("Token Pieces:")
        # Format tokens nicely, showing special characters
        formatted_tokens = []
        for token in tokens:
            # Replace special characters for better readability
            display_token = token.replace('Ġ', '▁')  # GPT-2 uses Ġ for spaces
            display_token = display_token.replace('▁', '▁')  # XLM-R uses ▁ for spaces
            formatted_tokens.append(display_token)
        
        print(f"  {formatted_tokens}")
        print()
        
        print("Token IDs:")
        print(f"  {token_ids}")
        print()
        
        print(f"Total Token Count: {token_count}")
        print("-" * 80)
        print()
    
    def compare_all_tokenizers(self):
        """
        Compare all tokenizers across all languages and display results.
        """
        print("=" * 80)
        print("TOKENIZATION RESULTS")
        print("=" * 80)
        print()
        
        # Initialize results storage
        for lang in self.test_sentences.keys():
            self.results[lang] = {}
        
        # Process each language
        for language, text in self.test_sentences.items():
            print(f"\n{'=' * 80}")
            print(f"LANGUAGE: {language.upper()}")
            print(f"{'=' * 80}\n")
            
            # Process each tokenizer
            for tokenizer_name, tokenizer in self.tokenizers.items():
                try:
                    # Tokenize the text
                    tokens, token_ids, token_count = self.tokenize_text(tokenizer, text)
                    
                    # Store results for comparison table
                    self.results[language][tokenizer_name] = token_count
                    
                    # Display the results
                    self.display_tokenization_result(
                        language, tokenizer_name, text, 
                        tokens, token_ids, token_count
                    )
                    
                except Exception as e:
                    print(f"Error tokenizing {language} with {tokenizer_name}:")
                    print(f"  {str(e)}")
                    print()
                    self.results[language][tokenizer_name] = "Error"
    
    def display_comparison_table(self):
        """
        Display a comparison table showing token counts for all languages and tokenizers.
        """
        print("\n" + "=" * 80)
        print("COMPARISON TABLE")
        print("=" * 80)
        print()
        
        # Table header
        header = f"{'Language':<15}"
        for tokenizer_name in self.tokenizers.keys():
            # Shorten names for table
            short_name = tokenizer_name.split('(')[0].strip()
            header += f"{short_name:>20}"
        
        print(header)
        print("-" * 80)
        
        # Table rows
        for language, counts in self.results.items():
            row = f"{language:<15}"
            for tokenizer_name in self.tokenizers.keys():
                count = counts.get(tokenizer_name, "N/A")
                if isinstance(count, int):
                    row += f"{count:>20}"
                else:
                    row += f"{count:>20}"
            print(row)
        
        print()
    
    def generate_conclusion(self):
        """
        Generate and display conclusions based on the tokenization results.
        """
        print("=" * 80)
        print("CONCLUSIONS")
        print("=" * 80)
        print()
        
        # Analyze results
        print("Key Findings:")
        print()
        
        # 1. Find most efficient tokenizer per language
        for language, counts in self.results.items():
            if all(isinstance(c, int) for c in counts.values()):
                min_tokenizer = min(counts, key=counts.get)
                min_count = counts[min_tokenizer]
                max_tokenizer = max(counts, key=counts.get)
                max_count = counts[max_tokenizer]
                
                print(f"• {language}:")
                print(f"  - Most efficient: {min_tokenizer} ({min_count} tokens)")
                print(f"  - Least efficient: {max_tokenizer} ({max_count} tokens)")
                print()
        
        # 2. General observations
        print("General Observations:")
        print()
        
        # Calculate average performance
        avg_scores = {}
        for tokenizer_name in self.tokenizers.keys():
            counts = [self.results[lang][tokenizer_name] 
                     for lang in self.results.keys() 
                     if isinstance(self.results[lang][tokenizer_name], int)]
            if counts:
                avg_scores[tokenizer_name] = sum(counts) / len(counts)
        
        if avg_scores:
            best_overall = min(avg_scores, key=avg_scores.get)
            print(f"• Best overall performance: {best_overall}")
            print(f"  (Average: {avg_scores[best_overall]:.2f} tokens)")
            print()
        
        # 3. Language-specific insights
        print("• Multilingual tokenizers (mBERT and XLM-R) are specifically designed")
        print("  to handle multiple scripts including Devanagari (Hindi) and Telugu.")
        print()
        print("• GPT-2's BPE tokenizer was primarily trained on English text, which")
        print("  may result in less efficient tokenization for non-Latin scripts.")
        print()
        print("• SentencePiece (XLM-R) often performs well across languages due to")
        print("  its language-agnostic, character-based approach.")
        print()
        print("• WordPiece (mBERT) balances multilingual support with vocabulary")
        print("  efficiency through its subword tokenization strategy.")
        print()
        
        print("=" * 80)
        print()


def main():
    """
    Main function to run the tokenizer comparison.
    """
    print("\n" + "=" * 80)
    print("TOKENIZER COMPARISON PROJECT")
    print("Comparing BPE, WordPiece, and SentencePiece")
    print("Languages: English, Telugu, Hindi")
    print("=" * 80)
    print()
    
    try:
        # Create comparator instance
        comparator = TokenizerComparator()
        
        # Load all tokenizers
        if not comparator.load_tokenizers():
            print("\nFailed to load tokenizers. Exiting...")
            sys.exit(1)
        
        # Compare tokenizers across all languages
        comparator.compare_all_tokenizers()
        
        # Display comparison table
        comparator.display_comparison_table()
        
        # Generate and display conclusions
        comparator.generate_conclusion()
        
        print("Program completed successfully!")
        print()
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Exiting...")
        sys.exit(0)
        
    except Exception as e:
        print(f"\nAn unexpected error occurred:")
        print(f"Error: {str(e)}")
        print("\nPlease check:")
        print("1. Internet connection is active")
        print("2. All required packages are installed (run: pip install -r requirements.txt)")
        print("3. Python version is 3.10 or later")
        sys.exit(1)


if __name__ == "__main__":
    main()
