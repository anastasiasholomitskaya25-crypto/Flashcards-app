import streamlit as st 
st.session_state["page"] = "home"
st.title("Flashcards AI creator")
st.write("Hello, I will help you to study better and faster!")
form_values = {"username": None}
with st.form(key="user_info_form"):
    form_values["username"] = st.text_input("Enter username//Введи никнейм")
    submit_button =st.form_submit_button(label="Submit")
    if submit_button:
        if not all (form_values):
            st.warning("Please, enter your username//Пожалуйста, введи никнейм")
        else:
            st.write("Let's move on")
if st.button("Move on"):
    st.session_state["page"] = "language"
    translations = {"English":{"flashcard_set":"Create a flashcard", "library":"Your library", "creating":{"Take a photo", "Send from gallery","Send a link"}},
                "Russian":{"flashcard_set":"Создать набор карточек", "library":"Твоя библиотека", "creating":{"Сделать фотографию", "Взять из галереи","Ссылка"}}}
    lang = st.segmented_control("Language / Язык", options=["English", "Russian"], default="English")
    t = translations[lang]
    if st.button(t["flashcard_set"]):
        st.session_state["page"] = "creating a flashcard"
        st.button(t["creating"])





