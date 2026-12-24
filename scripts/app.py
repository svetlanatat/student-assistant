import streamlit as st
from agents.router import route
from agents.qa_agent import answer_question
from agents.test_generator import generate_test
from agents.checker import check_answer
from db import init_db, save_result, get_weak_topics

st.set_page_config(page_title="Помощник студента", layout="wide")
st.title("ИИ-агент «Помощник студента»")

init_db()

tab1, tab2, tab3, tab4 = st.tabs(["Вопрос", "Тест", "Проверка", "Прогресс"])

with tab1:
    q = st.text_input("Задай вопрос по теме")
    if st.button("Ответить") and q:
        ans, src = answer_question(q)
        st.write(ans)
        if src:
            st.caption("Источники: " + ", ".join(src))

with tab2:
    topic = st.text_input("Тема теста")
    level = st.selectbox("Уровень", ["базовый", "средний", "продвинутый"])
    if st.button("Сгенерировать тест") and topic:
        st.write(generate_test(topic, level))

with tab3:
    q = st.text_input("Вопрос")
    a = st.text_area("Ответ студента")
    ref = st.text_input("Эталон")
    if st.button("Проверить") and a:
        st.write(check_answer(q, a, ref))
        save_result("student1", "ER-2", "базовый", 0.5)

with tab4:
    st.subheader("Темы для повторения")
    weak = get_weak_topics("student1")
    if weak:
        for comp, cnt in weak:
            st.write(f"{comp} — ошибок: {cnt}")
    else:
        st.success("Пока нет слабых тем")