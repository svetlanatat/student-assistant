def route(query: str) -> str:
    q = query.lower()
    if any(w in q for w in ["тест", "вопрос", "задани"]):
        return "test_generator"
    if any(w in q for w in ["провер", "оцен", "ошибк"]):
        return "checker"
    if any(w in q for w in ["найди", "поиск", "материал", "лекци"]):
        return "search"
    if any(w in q for w in ["прогресс", "результат", "повтор"]):
        return "analytics"
    return "qa_agent"