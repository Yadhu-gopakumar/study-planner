# test_run.py
from question_generator import generate_questions_from_pdf

pdf_path = "sample_notes.pdf"
questions = generate_questions_from_pdf(pdf_path)

for i, q in enumerate(questions, 1):
    print(f"{i}. {q}")
