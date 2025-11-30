import os
from dotenv import load_dotenv

from agent.tool_router import MedicalToolRouter

load_dotenv()  # Load .env file

def main():
    router = MedicalToolRouter()

    print("===== MEDICA MEDICAL AI AGENT =====")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Enter your medical question:\n> ")

        if question.lower() in ("exit", "quit"):
            print("Goodbye!")
            break

        response = router.route(question)
        print("\nAnswer:")
        print(response)
        print("\n--------------------------------------\n")

if __name__ == "__main__":
    main()
