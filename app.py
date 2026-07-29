import cohere

co = cohere.Client("YOUR_API_KEY_HERE")

print("=== COHERE DOCUMENT SUMMARIZER v2 ===")
print("Using Cohere's Chat API\n")

doc = input("Paste any text to summarize: ")

response = co.chat(
    message=f"Summarize this text in 3 sentences: {doc}"
)

print("\n--- COHERE SUMMARY ---")
print(response.text)
