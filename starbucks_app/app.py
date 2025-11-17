import streamlit as st
import json
import random
from datetime import datetime
import matplotlib.pyplot as plt

# ----- FUNCIONES -----
def cargar_json(ruta):
    """Leer archivo JSON."""
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)

def guardar_json(ruta, data):
    """Guardar datos en JSON."""
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def frase_motivacional(lista):
    """Selecciona una frase aleatoria."""
    return random.choice(lista)

def recomendaciones_nivel(nivel):
    """Recomendaciones según nivel de estrés."""
    if nivel <= 3:
        return "¡Estás tranquilo! Mantén tus hábitos y sigue así."
    elif nivel <= 6:
        return "Tómate un descanso de 5 minutos, respira profundo y haz una pausa activa."
    else:
        return "Te recomendamos una pausa de 10 minutos, ejercicios de respiración y hablar con alguien de confianza."

# ----- CARGA DE DATOS -----
usuarios = cargar_json("usuarios.json")
frases = cargar_json("frases.json")
ejercicios = cargar_json("ejercicios.json")

# ----- INTERFAZ STREAMLIT -----
st.title("Starbucks Wellness App ☕💚")

# Selección de usuario
nombre = st.selectbox("Selecciona tu nombre", list(usuarios.keys()))

# 1️⃣ Registro de estado emocional
st.header("1️⃣ Registra tu estado emocional")
estado = st.slider("Nivel de estrés (1 = tranquilo, 10 = muy estresado)", 1, 10, 5)

if st.button("Registrar"):
    fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    usuarios[nombre]["progreso"].append({"fecha": fecha, "estado": estado})
    guardar_json("usuarios.json", usuarios)
    st.success(f"Estado emocional registrado: {estado}")
    st.info(recomendaciones_nivel(estado))

# 2️⃣ Ejercicios rápidos
st.header("2️⃣ Ejercicios rápidos")
st.write(f"💪 Ejercicio recomendado: {frase_motivacional(ejercicios)}")

# 3️⃣ Frase motivacional
st.header("3️⃣ Frase motivacional")
st.write(frase_motivacional(frases))

# 4️⃣ Dashboard simple
st.header("4️⃣ Tu progreso")
progreso = usuarios[nombre]["progreso"]
if progreso:
    fechas = [p["fecha"] for p in progreso]
    estados = [p["estado"] for p in progreso]
    plt.figure(figsize=(8,4))
    plt.plot(fechas, estados, marker="o", linestyle="-", color="green")
    plt.xticks(rotation=45)
    plt.ylabel("Nivel de estrés")
    plt.xlabel("Fecha")
    plt.title(f"Progreso de {nombre}")
    plt.tight_layout()
    st.pyplot(plt)
else:
    st.write("Aún no tienes registros.")