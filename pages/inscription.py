import streamlit as st
from db_operations.insertion import insert

st.set_page_config(page_title="Se connecter — BusOpti", page_icon="🚌",
                   initial_sidebar_state="collapsed")

with open("styling/style-conn-insc.css", "r", encoding="utf-8") as f:
    content = f.read()
    f.close()
st.markdown(content, unsafe_allow_html=True)

st.title("S'inscrire")
with st.form("S'inscrire"):
    # connection to database
    conn = st.connection('mysql', type='sql')  
    #
    role = st.radio("Vous êtes :", ["Un Individu", "Une Etablissement"], horizontal=True)
    nom = st.text_input("Nom")
    email = st.text_input("Adresse e-mail", placeholder="nom@exemple.com")
    mot_de_passe = st.text_input("Mot de passe", type="password")
    envoyer = st.form_submit_button("Se connecter", width="stretch")


if envoyer:
    if not email or not mot_de_passe or not nom:
        st.error("Remplissez tout les champs.")
    elif "@" not in email:
        st.error("Cette adresse e-mail n'est pas valide.")
    else:
        # connection to database
        conn = st.connection('mysql', type='sql') 
        with conn.session as s:
            if role == "Un Individu":
                    insert(s, nom, email, mot_de_passe)
                    st.session_state["role"] = "Un Individu"
                    st.switch_page("app.py") 
                
            elif role == "Une Etablissement":
                    insert(s, nom, email, mot_de_passe)
                    st.session_state["role"] = "Une Etablissement"
                    st.switch_page("app.py")
        # 
        st.info("")

