# main.py
from app.hf_agent import answer_question
from app.logger import log_interaction
from app.evaluator import simple_evaluator

if __name__ == "__main__":
    print("HF FAQ Agent ready! Type 'exit' to quit.")
    while True:
        question = input("Question: ")
        if question.lower() in ["exit", "quit"]:
            break

        answer, context = answer_question(question)
        print("\nAnswer:\n", answer, "\n")

        log_file = log_interaction(question, answer, context=context)
        print("Logged interaction to:", log_file)

        evaluation = simple_evaluator(question, answer, context)
        print("Evaluation Summary:", evaluation.summary)
        for check in evaluation.checklist:
            print(check)
        print("\n---\n")
