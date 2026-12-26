
from app.claude_client import ask_claude

answer = ask_claude(
    "Explain what a university regulation is in simple English."
)

print("\nClaude response:\n")
print(answer)
