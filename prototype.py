import streamlit as st
import random
import time

st.set_page_config(page_title="Mijn Vriend Putsie 🐾", layout="centered")

# --- CSS VOOR SCHATTIGE LOOK & ANIMATIES ---
st.markdown("""
<style>
    .stApp { background: linear-gradient(180deg, #FFDEE9 0%, #B5FFFC 100%); }

    /* De Putsie Pet */
    .pet-container {
        display: flex;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        padding: 50px;
    }

    .putsie-body {
        width: 120px;
        height: 120px;
        background: #00d2ff;
        border: 5px solid white;
        border-radius: 30px; /* Rondere hoeken voor schattigheid */
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 50px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        animation: bounce 2s ease-in-out infinite;
        cursor: pointer;
        transition: 0.3s;
    }

    .putsie-body:hover {
        transform: scale(1.1);
        background: #00e5ff;
    }

    @keyframes bounce {
        0%, 100% { transform: translateY(0); }
        50% { transform: translateY(-25px); }
    }

    .shadow {
        width: 100px;
        height: 15px;
        background: rgba(0,0,0,0.1);
        border-radius: 50%;
        margin-top: 10px;
    }

    /* Dialoogwolkje */
    .chat-bubble {
        background: white;
        padding: 15px 25px;
        border-radius: 30px;
        border: 3px solid #00d2ff;
        margin-bottom: 20px;
        font-weight: bold;
        color: #333;
        position: relative;
        box-shadow: 0 5px 15px rgba(0,0,0,0.05);
    }
</style>
""", unsafe_allow_html=True)

# --- STATUS BEHEREN ---
if 'vriendschap' not in st.session_state:
    st.session_state.vriendschap = 0
    st.session_state.energie = 100
    st.session_state.mood = "😊"
    st.session_state.tekst = "Hoi Elliot! Ben je daar weer? Ik heb je gemist!"

# --- FUNCTIES VOOR INTERACTIE ---
def praten(type):
    blij_tekst = ["Je bent mijn beste vriend!", "Zullen we samen iets leuks doen?", "Ik vind je echt aardig!", "Knuffel?"]
    eten_tekst = ["Nom nom! Dat smaakt heerlijk!", "Dankjewel voor het lekkers!", "Ik zat net te denken aan eten!"]
    spel_tekst = ["Wiiiieeee! Nog een keer!", "Ik ben de beste in spelletjes!", "Dit is super leuk!"]
    
    if type == "blij": st.session_state.tekst = random.choice(blij_tekst)
    if type == "eten": st.session_state.tekst = random.choice(eten_tekst)
    if type == "spel": st.session_state.tekst = random.choice(spel_tekst)

# --- HET SCHERM ---
st.title("🐾 Putsie: Jouw AI Vriend")

# De dialoog van Putsie
st.markdown(f"<center><div class='chat-bubble'>{st.session_state.tekst}</div></center>", unsafe_allow_html=True)

# Putsie zelf
st.markdown(f"""
<div class='pet-container'>
    <div class='putsie-body'>{st.session_state.mood}</div>
    <div class='shadow'></div>
</div>
""", unsafe_allow_html=True)

# Stats
col1, col2 = st.columns(2)
col1.metric("💕 Vriendschap Level", st.session_state.vriendschap)
col2.metric("⚡ Energie", f"{st.session_state.energie}%")

st.divider()

# Knoppen om te spelen
c1, c2, c3 = st.columns(3)

with c1:
    if st.button("🍎 Eten Geven"):
        st.session_state.energie = min(100, st.session_state.energie + 20)
        st.session_state.mood = "😋"
        praten("eten")
        st.rerun()

with c2:
    if st.button("🎾 Spelen"):
        if st.session_state.energie > 20:
            st.session_state.vriendschap += 5
            st.session_state.energie -= 20
            st.session_state.mood = "🤩"
            praten("spel")
            st.rerun()
        else:
            st.warning("Putsie is te moe om te spelen...")

with c3:
    if st.button("👋 Aaien"):
        st.session_state.vriendschap += 1
        st.session_state.mood = "🥰"
        praten("blij")
        st.rerun()

# Automatische reset van gezichtje na actie
if st.session_state.mood != "😊":
    time.sleep(1) # Even wachten om zijn blije gezichtje te zien
    st.session_state.mood = "😊"
    st.metric("Energie niveau", f"{st.session_state.pet_energy}%")

# Shop Simulaie
st.info("💡 Straks in de echte game: Kost 1.000.000 🪙 om deze vriend vrij te spelen!")
