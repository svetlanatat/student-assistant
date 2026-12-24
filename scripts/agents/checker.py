import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def check_answer(question, student_answer, reference_answer):
    llm = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.1
    )
    prompt = (
        f"Вопрос: {question}\n"
        f"Ответ студента: {student_answer}\n"
        f"Эталон: {reference_answer}\n"
        f"Оцени ответ студента (0-1), укажи ошибки и объясни правильный путь."
    )
    response = llm.invoke(prompt)
    return response.content
