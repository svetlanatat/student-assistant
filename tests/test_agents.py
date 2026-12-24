import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "scripts")))

from agents.router import route

def test_router_qa():
    assert route("объясни градиентный спуск") == "qa_agent"

def test_router_test():
    assert route("сгенерируй тест по нейросетям") == "test_generator"

def test_router_check():
    assert route("проверь мой ответ") == "checker"

def test_router_search():
    assert route("найди материал про RAG") == "search"

def test_router_analytics():
    assert route("покажи прогресс") == "analytics"
