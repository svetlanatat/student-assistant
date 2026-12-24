import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()

def generate_test(topic, level="базовый", n=5):
    llm = ChatOpenAI(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        api_key=os.getenv("OPENAI_API_KEY"),
        temperature=0.4
    )
    prompt = (
        f"Сгенерируй {n} тестовых вопросов по теме «{topic}» "
        f"уровня «{level}» для студентов. Формат: вопрос, 4 варианта ответа (A-D), "
        f"правильный ответ, краткое объяснение. Верни в виде JSON-списка."
    )
    response = llm.invoke(prompt)
    return response.content