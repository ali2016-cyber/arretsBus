import streamlit as st
from sqlalchemy import text
import hashlib


def recupere(s, email, table):
        
    resultat = s.execute(
        text(f"SELECT motDepass FROM {table} where email = :email"),
        {
            "email": email
        }
    )
    mot_de_passe = resultat.scalar_one_or_none()
    
    return mot_de_passe
    
 
        
    