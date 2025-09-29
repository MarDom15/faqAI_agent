# evaluator.py
from pydantic import BaseModel

class EvaluationCheck(BaseModel):
    check_name: str
    justification: str
    check_pass: bool

class EvaluationChecklist(BaseModel):
    checklist: list[EvaluationCheck]
    summary: str

def simple_evaluator(question, answer, context):
    checklist = []
    check_pass = any(word.lower() in answer.lower() for word in question.split() if len(word) > 3)
    checklist.append(EvaluationCheck(
        check_name="answer_relevant",
        justification="Answer contains keywords from the question.",
        check_pass=check_pass
    ))
    check_pass = "source:" in answer
    checklist.append(EvaluationCheck(
        check_name="answer_citations",
        justification="Answer includes source references from FAQ.",
        check_pass=check_pass
    ))
    summary = f"{sum(c.check_pass for c in checklist)}/{len(checklist)} checks passed."
    return EvaluationChecklist(checklist=checklist, summary=summary)
