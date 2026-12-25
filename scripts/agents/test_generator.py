from agents.ollama_client import OllamaLLM

def generate_test(topic, level="базовый", n=5):
    llm = OllamaLLM(temperature=0.4)
    prompt = (
        f"Сгенерируй {n} тестовых вопросов по теме «{topic}» "
        f"уровня «{level}» для студентов. Формат: вопрос, 4 варианта ответа (A-D), "
        f"правильный ответ, краткое объяснение. Верни в виде JSON-списка."
    )
    response = llm.invoke(prompt)
    return response.content