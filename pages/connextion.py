import streamlit as st
from sqlalchemy import text
from db_operations.recupere import recupere
from db_operations.insertion import hash_password

st.set_page_config(page_title="Se connecter — BusOpti", page_icon="🚌",
                   initial_sidebar_state="collapsed")

with open("styling/style-conn-insc.css", "r", encoding="utf-8") as f:
    content = f.read()
    f.close()
st.markdown(content, unsafe_allow_html=True)

st.title("Se connecter")

with st.form("connexion"):
    role = st.radio("Vous êtes :", ["Un Individu", "Une Etablissement"], horizontal=True)
    nom = st.text_input("Nom")
    email = st.text_input("Adresse e-mail", placeholder="nom@exemple.com")
    mot_de_passe = st.text_input("Mot de passe", type="password")
    envoyer = st.form_submit_button("Se connecter", width="stretch")


if envoyer:
    if not email or not mot_de_passe:
        st.error("Remplissez les deux champs.")
    elif "@" not in email:
        st.error("Cette adresse e-mail n'est pas valide.")
    else:
        conn = st.connection('mysql', type='sql') 
        with conn.session as s:
            if role == "Un Individu":
                if(hash_password(mot_de_passe) == recupere(s, email, "PERSONNEL")):
                    st.session_state["est_connecte"] = True
                    st.session_state["nom"] = nom
                    st.switch_page("app.py")
                else:
                    st.info("L'utilisateur n'est pas reconue")
            elif role == "Une Etablissement":
                if(hash_password(mot_de_passe) == recupere(s, email, "ETABLISSEMENT")):
                    st.session_state["est_connecte"] = True
                    st.session_state["nom"] = nom
                    st.switch_page("app.py")
                else:
                    st.info("L'utilisateur n'est pas reconue")

st.page_link("app.py", label="Retour à l'accueil", icon=":material/arrow_back:")