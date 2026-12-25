from agents.ollama_client import OllamaLLM

def check_answer(question, student_answer, reference_answer):
    llm = OllamaLLM(temperature=0.1)
    prompt = (
        f"Вопрос: {question}\n"
        f"Ответ студента: {student_answer}\n"
        f"Эталон: {reference_answer}\n"
        f"Оцени ответ студента (0-1), укажи ошибки и объясни правильный путь."
    )
    response = llm.invoke(prompt)
    return response.content