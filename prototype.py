import streamlit as st
import random

st.set_page_config(page_title="Putsie Pet Lab 🧪", layout="centered")

# --- CSS VOOR DE 3D KUBUS & ANIMATIES ---
st.markdown("""
<style>
    /* De achtergrond van het lab */
    .stApp {
        background: radial-gradient(circle, #2c3e50, #000000);
    }

    /* De Putsie Container */
    .pet-stage {
        height: 300px;
        display: flex;
        justify-content: center;
        align-items: center;
        perspective: 800px;
    }

    /* De Kubus (Putsie) */
    .cube {
        width: 100px;
        height: 100px;
        position: relative;
        transform-style: preserve-3d;
        animation: float 3s ease-in-out infinite;
        transition: transform 0.5s;
    }

    .cube:hover {
        transform: scale(1.2) rotateY(20deg);
    }

    /* De kanten van de kubus */
    .face {
        position: absolute;
        width: 100px;
        height: 100px;
        background: rgba(0, 210, 255, 0.8);
        border: 2px solid white;
        box-shadow: inset 0 0 20px rgba(255,255,255,0.5);
        display: flex;
        justify-content: center;
        align-items: center;
        font-size: 40px;
    }

    .front  { transform: translateZ(50px); }
    .back   { transform: rotateY(180deg) translateZ(50px); }
    .top    { transform: rotateX(90deg) translateZ(50px); }
    .bottom { transform: rotateX(-90deg) translateZ(50px); }
    .left   { transform: rotateY(-90deg) translateZ(50px); }
    .right  { transform: rotateY(90deg) translateZ(50px); }

    /* De Schaduw op de grond */
    .shadow {
        width: 80px;
        height: 20px;
        background: rgba(0,0,0,0.5);
        border-radius: 50%;
        filter: blur(5px);
        margin: 0 auto;
        animation: shadow-size 3s ease-in-out infinite;
    }

    @keyframes float {
        0%, 100% { transform: translateY(0) rotateX(0) rotateY(0); }
        50% { transform: translateY(-20px) rotateX(10deg) rotateY(10deg); }
    }

    @keyframes shadow-size {
        0%, 100% { transform: scale(1); opacity: 0.5; }
        50% { transform: scale(1.2); opacity: 0.2; }
    }

    /* Dialoog Bubbel */
    .bubble {
        background: white;
        border-radius: 20px;
        padding: 15px;
        color: black;
        font-weight: bold;
        text-align: center;
        margin-bottom: 20px;
        position: relative;
        border: 3px solid #00d2ff;
    }
</style>
""", unsafe_allow_html=True)

# --- LOGICA VOOR DE PET ---
if 'pet_energy' not in st.session_state:
    st.session_state.pet_energy = 50
    st.session_state.pet_mood = "Blij"

# Dialoogjes
quotes = [
    "Hoi Elliot! Gaan we vandaag programmeren?",
    "Ik heb honger... Heb je een koekje?",
    "Wist je dat Llama 3.1 mijn neefje is?",
    "Zullen we de lockdown weer aanzetten? Just for fun?",
    "Ik voel me 3D vandaag!",
    "Geef me 1.000.000 munten en ik word je beste vriend!"
]

# --- DISPLAY ---
st.title("🤖 Putsie Pet Lab")
st.write("Test hier je nieuwe AI vriend.")

# De dialoog van de kubus
if st.button("Klik op Putsie om te praten"):
    st.session_state.current_quote = random.choice(quotes)

if 'current_quote' in st.session_state:
    st.markdown(f"<div class='bubble'>{st.session_state.current_quote}</div>", unsafe_allow_html=True)

# De Kubus Visual
st.markdown("""
<div class="pet-stage">
    <div class="cube">
        <div class="face front">👁️</div>
        <div class="face back">💎</div>
        <div class="face right">✨</div>
        <div class="face left">✨</div>
        <div class="face top">🎩</div>
        <div class="face bottom">⚙️</div>
    </div>
</div>
<div class="shadow"></div>
""", unsafe_allow_html=True)

st.divider()

# Interactie Menu
col1, col2 = st.columns(2)
with col1:
    if st.button("🍎 Geef Eten"):
        st.session_state.pet_energy += 10
        st.success("Nom nom nom! Energie +10")

with col2:
    st.metric("Energie niveau", f"{st.session_state.pet_energy}%")

# Shop Simulaie
st.info("💡 Straks in de echte game: Kost 1.000.000 🪙 om deze vriend vrij te spelen!")
