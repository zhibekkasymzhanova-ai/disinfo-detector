import streamlit as st
import re
from textblob import TextBlob

st.set_page_config(page_title="Дезинфо-детектор", layout="centered")

st.title("🧠 AI-негізіндегі дезинформацияны анықтау құралы")
st.write("Тарихи және қоғамдық мәтіндердегі дезинформация қаупін алдын ала бағалау")

text = st.text_area("🔍 Мәтінді осы жерге енгізіңіз:", height=220)

def detect_disinfo(text):
    score = 0
    reasons = []

    # 1. Дереккөз жоқ
    if not re.search(r"(дерек|сілтеме|source|http)", text.lower()):
        score += 2
        reasons.append("Дереккөз көрсетілмеген")

    # 2. Эмоциялық тіл
    sentiment = TextBlob(text).sentiment.polarity
    if sentiment > 0.6 or sentiment < -0.6:
        score += 1
        reasons.append("Эмоциялық бояуы жоғары")

    # 3. Абсолютті сөздер
    absolute_words = ["ешқашан", "әрқашан", "бәрі", "толығымен", "100%"]
    if any(word in text.lower() for word in absolute_words):
        score += 1
        reasons.append("Абсолютті тұжырымдар қолданылған")

    # 4. Белгісіз автор
    vague_sources = ["ғалымдар айтуынша", "тарихшылардың пікірінше", "көпшілік біледі"]
    if any(phrase in text.lower() for phrase in vague_sources):
        score += 2
        reasons.append("Нақты емес дереккөздер қолданылған")

    # 5. Дата жоқ
    if not re.search(r"\d{4}", text):
        score += 1
        reasons.append("Нақты тарихи дата көрсетілмеген")

    return score, reasons

if st.button("🔎 Тексеру"):
    if text.strip() == "":
        st.warning("Мәтін енгізіңіз")
    else:
        score, reasons = detect_disinfo(text)

        if score <= 2:
            st.success("🟢 Қауіп деңгейі: ТӨМЕН")
        elif score <= 5:
            st.warning("🟡 Қауіп деңгейі: КҮМӘНДІ")
        else:
            st.error("🔴 Қауіп деңгейі: ЖОҒАРЫ")

        st.markdown("### 🔎 Анықталған белгілер:")
        for r in reasons:
            st.write("–", r)

        st.info("⚠️ Бұл құрал түпкілікті шешім емес. Қосымша дереккөздермен тексеру ұсынылады.")
