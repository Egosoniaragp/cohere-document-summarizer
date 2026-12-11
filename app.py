import os
import cohere

api_key = os.environ.get("CO_API_KEY")
if not api_key:
    raise ValueError("Missing CO_API_KEY environment variable.")

co = cohere.Client(api_key)

print("=== COHERE DOCUMENT SUMMARIZER v2 ===")
doc = input("Paste any text to summarize: ")

response = co.chat(
    message=f"Summarize this text in plain language in 3 sentences: {doc}"
)

print("\n--- COHERE SUMMARY ---")
print(response.text)
