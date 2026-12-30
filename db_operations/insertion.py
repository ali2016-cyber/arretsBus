import streamlit as st
from sqlalchemy import text
import hashlib

##### defining the hashing function
def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()
#######################
def insert(s, nom, email, mot_de_passe):
    try:
        s.execute(
            text('INSERT INTO PERSONNEL (nom, email, motDepass) VALUES(:nom,:email,:mot_de_passe)'),
            {
            "nom": nom,
            "email": email,
            "mot_de_passe": hash_password(mot_de_passe)
            }
        )
        s.commit()
        st.session_state["est_connecte"] = True
        st.session_state["nom"] = nom
    except :
        print("les infos ne sont pas enregistrer au BD", e) 

