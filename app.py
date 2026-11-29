import streamlit as st
import speech_recognition as sr
import edge_tts
import asyncio
from difflib import SequenceMatcher
from deep_translator import MyMemoryTranslator
import urllib.request
import urllib.parse
import json
import random
import re
import os
import io

# Configuración visual de la pestaña y diseño adaptable a celular
st.set_page_config(
    page_title="Entrenador de Pronunciación",
    page_icon="🎙️",
    layout="centered"
)

VOCES_DISPONIBLES = {
    "🇺🇸 Femenina 1 (Aria - Clara)": "en-US-AriaNeural",
    "🇺🇸 Femenina 2 (Jenny - Expresiva)": "en-US-JennyNeural",
    "🇺🇸 Masculina 1 (Guy - Pausada)": "en-US-GuyNeural",
    "🇺🇸 Masculina 2 (Christopher - Profunda)": "en-US-ChristopherNeural"
}

FRASES_RESPALDO = [
    "I would really appreciate it if you could send me the report today.",
    "Although it was raining heavily, we decided to go for a walk.",
    "Could you please tell me how to get to the nearest subway station?"
]

def cargar_frases_locales():
    if os.path.exists("frases.txt"):
        with open("frases.txt", "r", encoding="utf-8") as f:
            lineas = [l.strip() for l in f if l.strip()]
        if lineas:
            return lineas
    return FRASES_RESPALDO

@st.cache_data(show_spinner=False)
def traducir_texto(frase):
    try:
        texto_codificado = urllib.parse.quote(frase)
        url = f"https://googleapis.com{texto_codificado}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as respuesta:
            datos = json.loads(respuesta.read().decode('utf-8'))
            return "".join([bloque for bloque in datos if bloque])
    except Exception:
        try:
            return MyMemoryTranslator(source='en-US', target='es-ES').translate(frase)
        except Exception:
            return "Traducción no disponible en este momento."

async def _generar_audio_bytes(texto, codigo_voz, velocidad):
    comunicador = edge_tts.Communicate(texto, codigo_voz, rate=velocidad)
    audio_bytes = b""
    async for chunk in comunicador.stream():
        if chunk["type"] == "audio":
            audio_bytes += chunk["data"]
    return audio_bytes

@st.cache_data(show_spinner=False)
def obtener_audio_referencia(texto, codigo_voz, velocidad):
    return asyncio.run(_generar_audio_bytes(texto, codigo_voz, velocidad))

def limpiar_texto(texto):
    return re.sub(r'[^\w\s]', '', texto.lower()).strip()

def analizar_palabras(objetivo, usuario):
    palabras_obj = limpiar_texto(objetivo).split()
    palabras_usr = limpiar_texto(usuario).split()
    faltantes = [p for p in palabras_obj if p not in palabras_usr]
    if not faltantes:
        return True, "✅ ¡Todas las palabras fueron reconocidas correctamente!"
    return False, f"⚠️ Palabras a mejorar o no detectadas: {', '.join(faltantes)}"
# Inicializar estado de la sesión
if "frases" not in st.session_state:
    st.session_state.frases = cargar_frases_locales()
if "linea_actual" not in st.session_state:
    st.session_state.linea_actual = random.choice(st.session_state.frases)
if "contador_grabacion" not in st.session_state:
    st.session_state.contador_grabacion = 0

def cambiar_frase():
    st.session_state.linea_actual = random.choice(st.session_state.frases)
    st.session_state.contador_grabacion += 1

# --- ENCABEZADO Y BARRA LATERAL ---
st.title("🎙️ English Pronunciation Trainer")
st.caption("Practica tu pronunciación desde PC o celular")

with st.sidebar:
    st.header("⚙️ Configuración")
    voz_elegida = st.selectbox("Voz americana:", list(VOCES_DISPONIBLES.keys()))
    velocidad_elegida = st.radio(
        "Velocidad de audio:",
        options=["+0%", "-30%"],
        format_func=lambda x: "Normal (1.0x)" if x == "+0%" else "Lento (0.7x)",
        horizontal=True
    )
    
    st.divider()
    st.subheader("📂 Crea tus propias 8 frases cortas en un archivo Notas y cargalo")
    archivo_subido = st.file_uploader("Sube un archivo .txt", type=["txt"])
    if archivo_subido is not None:
        contenido = archivo_subido.read().decode("utf-8")
        nuevas = [l.strip() for l in contenido.splitlines() if l.strip()]
        if nuevas and nuevas != st.session_state.frases:
            st.session_state.frases = nuevas
            cambiar_frase()
            st.success(f"{len(nuevas)} frases cargadas")

# --- TARJETA DE FRASE Y TRADUCCIÓN ---
linea = st.session_state.linea_actual
if "|" in linea:
    frase_en, traduccion_es = [p.strip() for p in linea.split("|", 1)]
else:
    frase_en = linea
    traduccion_es = traducir_texto(frase_en)

with st.container(border=True):
    col_titulo, col_ojo = st.columns([3, 1.5])
    col_titulo.markdown("**Frase a pronunciar:**")
    ver_traduccion = col_ojo.toggle("Mostrar traducción", value=True)
    
    st.markdown(f"### \"{frase_en}\"")
    
    if ver_traduccion:
        st.info(f"🇪🇸 {traduccion_es}")
    else:
        st.caption("🇪🇸 *[ Traducción oculta ]*")

# --- CONTROLES DE AUDIO Y SIGUIENTE FRASE ---
col_audio, col_sig = st.columns([3, 1.2])

with col_audio:
    codigo_voz = VOCES_DISPONIBLES[voz_elegida]
    audio_mp3 = obtener_audio_referencia(frase_en, codigo_voz, velocidad_elegida)
    st.audio(audio_mp3, format="audio/mp3")

with col_sig:
    st.button("⏭️ Siguiente", on_click=cambiar_frase, use_container_width=True)

# --- GRABACIÓN DEL MICRÓFONO (COMPATIBLE CON CELULAR Y PC) ---
st.markdown("### 🎤 Tu turno")
audio_grabado = st.audio_input(
    "Presiona el micrófono, lee la frase y detén la grabación:",
    key=f"mic_{st.session_state.contador_grabacion}"
)

if audio_grabado is not None:
    with st.spinner("Analizando tu pronunciación..."):
        reconocedor = sr.Recognizer()
        try:
            bytes_audio = audio_grabado.read()
            with sr.AudioFile(io.BytesIO(bytes_audio)) as fuente:
                datos_voz = reconocedor.record(fuente)
                texto_usuario = reconocedor.recognize_google(datos_voz, language="en-US")
            
            puntaje = SequenceMatcher(
                None, limpiar_texto(frase_en), limpiar_texto(texto_usuario)
            ).ratio() * 100
            
            exito, mensaje_palabras = analizar_palabras(frase_en, texto_usuario)
            
            with st.container(border=True):
                st.write(f"**Lo que entendí:** \"{texto_usuario}\"")
                st.metric("Precisión", f"{puntaje:.1f}%")
                if exito:
                    st.success(mensaje_palabras)
                else:
                    st.warning(mensaje_palabras)
                    
        except sr.UnknownValueError:
            st.error("❌ No se entendió el audio. Habla más cerca del micrófono e inténtalo de nuevo.")
        except sr.RequestError:
            st.error("⚠️ Error de conexión con el servicio de reconocimiento de voz.")
