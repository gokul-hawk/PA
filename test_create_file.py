from agent import run_agent

print("--- Testing Create File Fallback ---")
# Simulate a case where the model might output text instead of a tool call
response = run_agent("Create a file named test_creation.txt with content 'Success'")
print(f"Response: {response}")
