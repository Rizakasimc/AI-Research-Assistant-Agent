
from agents.main_agent import ask_research_assistant

print("===== AI RESEARCH ASSISTANT =====")

while True:

    question = input("\nWhat would you like me to do? ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    print("\nAssistant is working...\n")

    answer = ask_research_assistant(question)

    print("\n===== ASSISTANT RESPONSE =====\n")
    print(answer)
