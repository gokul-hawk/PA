from agent import run_agent

print("--- Testing Time Tool ---")
response = run_agent("What time is it?")
print(f"Response: {response}")

print("\n--- Testing System Info Tool ---")
response = run_agent("Tell me about my system")
print(f"Response: {response}")
