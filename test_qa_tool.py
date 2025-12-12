from agent import run_agent

print("--- Testing General Q&A Tool ---")
response = run_agent("Who is the founder of Microsoft?")
print(f"Response: {response}")

print("\n--- Testing Time Tool (Regression) ---")
response = run_agent("What time is it?")
print(f"Response: {response}")
