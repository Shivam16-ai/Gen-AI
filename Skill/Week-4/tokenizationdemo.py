import tiktoken

# Step 1: Load the tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

# Step 2: Enter input text
text = "Tokenization is fun!"

# Step 3: Convert text into Token IDs
token_ids = encoding.encode(text)

# Step 4: Display original text
print("Original Text:", text)

# Step 5: Display Token IDs
print("Token IDs:", token_ids)

# Step 6: Display each token and its ID
print("\nIndividual Tokens:")

for token_id in token_ids:
    token = encoding.decode([token_id])
    print(token, "=", token_id)

# Step 7: Count total tokens
print("\nTotal Tokens:", len(token_ids))

# Step 8: Convert IDs back into text
print("Decoded Text:", encoding.decode(token_ids))