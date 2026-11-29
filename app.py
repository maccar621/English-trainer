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

st.set_page_config(
    page_title="Bilingual Pronunciation Trainer",
    page_icon="🌐",
    layout="centered"
)

CONFIG_IDIOMAS = {
    "🇺🇸 Aprender Inglés (Learn English)": {
        "codigo_origen": "en",
        "codigo_destino": "es",
        "codigo_stt": "en-US",
        "bandera_destino": "🇪🇸",
        "archivo_local": "frases_en.txt",
        "voces": {
            "🇺🇸 Femenina 1 (Aria - Clara)": "en-US-AriaNeural",
            "🇺🇸 Femenina 2 (Jenny - Expresiva)": "en-US-JennyNeural",
            "🇺🇸 Masculina 1 (Guy - Pausada)": "en-US-GuyNeural",
            "🇺🇸 Masculina 2 (Christopher - Profunda)": "en-US-ChristopherNeural"
        },
        "frases_respaldo": [
            "I would really appreciate it if you could send me the report today.",
            "Although it was raining heavily, we decided to go for a walk.",
            "She has been working at that international company for three years.",
            "Could you please tell me how to get to the nearest subway station?",
            "If I had known about the traffic, I would have left earlier.",
            "Learning a new language requires patience, practice, and dedication."
        ]
    },
    "🇪🇸 Aprender Español (Learn Spanish)": {
        "codigo_origen": "es",
        "codigo_destino": "en",
        "codigo_stt": "es-MX",
        "bandera_destino": "🇺🇸",
        "archivo_local": "frases_es.txt",
        "voces": {
            "🇲🇽 Femenina 1 (Dalia - Clara)": "es-MX-DaliaNeural",
            "🇲🇽 Masculina 1 (Jorge - Pausada)": "es-MX-JorgeNeural",
            "🇨🇴 Femenina 2 (Salomé - Expresiva)": "es-CO-SalomeNeural",
            "🇪🇸 Masculina 2 (Álvaro - Articulada)": "es-ES-AlvaroNeural"
        },
        "frases_respaldo": [
            "Me gustaría saber a qué hora sale el próximo tren hacia el centro.",
            "Aunque estaba lloviendo mucho, decidimos salir a caminar por el parque.",
            "Ella ha estado trabajando en esa empresa internacional durante tres años.",
            "¿Podrías decirme por favor cómo llegar a la estación más cercana?",
            "Aprender un nuevo idioma requiere paciencia, práctica y dedicación.",
            "Espero tener noticias tuyas tan pronto como sea posible."
        ]
    }
}

def cargar_frases_idioma(config):
    archivo = config["archivo_local"]
    if os.path.exists(archivo):
        with open(archivo, "r", encoding="utf-8") as f:
            lineas = [l.strip() for l in f if l.strip()]
        if lineas:
            return lineas
    return config["frases_respaldo"]

@st.cache_data(show_spinner=False)
def traducir_texto(frase, origen, destino):
    try:
        texto_codificado = urllib.parse.quote(frase)
        url = f"https://googleapis.com{origen}&tl={destino}&dt=t&q={texto_codificado}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=5) as respuesta:
            datos = json.loads(respuesta.read().decode('utf-8'))
            return "".join([bloque for bloque in datos if bloque])
    except Exception:
        try:
            src_mm = "en-US" if origen == "en" else "es-ES"
            tgt_mm = "es-ES" if destino == "es" else "en-US"
            return MyMemoryTranslator(source=src_mm, target=tgt_mm).translate(frase)
        except Exception:
            return "Traducción no disponible / Translation unavailable."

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
    # Conserva letras con tilde y ñ para evaluar correctamente en español e inglés
    return re.sub(r'[^\w\s]', '', texto.lower()).strip()

def analizar_palabras(objetivo, usuario, es_ingles):
    palabras_obj = limpiar_texto(objetivo).split()
    palabras_usr = limpiar_texto(usuario).split()
    faltantes = [p for p in palabras_obj if p not in palabras_usr]
    if not faltantes:
        msg = "✅ ¡Todas las palabras fueron reconocidas correctamente!" if es_ingles else "✅ All words were recognized correctly!"
        return True, msg
    etiqueta = "⚠️ Palabras a mejorar / no detectadas:" if es_ingles else "⚠️ Words to improve / not detected:"
    return False, f"{etiqueta} {', '.join(faltantes)}"
# --- BARRA LATERAL: SELECCIÓN DE IDIOMA Y CONFIGURACIÓN ---
with st.sidebar:
    st.header("🌐 Idioma / Language")
    modo_idioma = st.selectbox(
        "¿Qué quieres practicar? / What do you want to practice?",
        list(CONFIG_IDIOMAS.keys())
    )
    config = CONFIG_IDIOMAS[modo_idioma]
    es_aprendiendo_ingles = (config["codigo_origen"] == "en")

    # Reiniciar banco si el usuario cambia de idioma
    if st.session_state.get("idioma_activo") != modo_idioma:
        st.session_state.idioma_activo = modo_idioma
        st.session_state.frases = cargar_frases_idioma(config)
        st.session_state.linea_actual = random.choice(st.session_state.frases)
        st.session_state.contador_grabacion = st.session_state.get("contador_grabacion", 0) + 1

    st.divider()
    st.header("⚙️ Voz / Voice")
    voz_elegida = st.selectbox(
        "Locutor / Speaker:",
        list(config["voces"].keys())
    )
    velocidad_elegida = st.radio(
        "Velocidad / Speed:",
        options=["+0%", "-30%"],
        format_func=lambda x: "Normal (1.0x)" if x == "+0%" else "Lento / Slow (0.7x)",
        horizontal=True
    )

    st.divider()
    st.subheader("📂 Frases propias / Custom file")
    archivo_subido = st.file_uploader("Sube un .txt / Upload a .txt", type=["txt"])
    if archivo_subido is not None:
        contenido = archivo_subido.read().decode("utf-8")
        nuevas = [l.strip() for l in contenido.splitlines() if l.strip()]
        if nuevas and nuevas != st.session_state.frases:
            st.session_state.frases = nuevas
            st.session_state.linea_actual = random.choice(st.session_state.frases)
            st.session_state.contador_grabacion += 1
            st.success(f"{len(nuevas)} frases cargadas / loaded")

def cambiar_frase():
    st.session_state.linea_actual = random.choice(st.session_state.frases)
    st.session_state.contador_grabacion += 1

# --- ENCABEZADO PRINCIPAL ---
if es_aprendiendo_ingles:
    st.title("🎙️ Entrenador de Pronunciación en Inglés")
    st.caption("Escucha la frase en inglés, repite en voz alta y revisa tu precisión")
else:
    st.title("🎙️ Spanish Pronunciation Trainer")
    st.caption("Listen to the Spanish phrase, repeat out loud, and check your accuracy")

# --- TARJETA DE FRASE Y TRADUCCIÓN ---
linea = st.session_state.linea_actual
if "|" in linea:
    frase_objetivo, traduccion = [p.strip() for p in linea.split("|", 1)]
else:
    frase_objetivo = linea
    traduccion = traducir_texto(frase_objetivo, config["codigo_origen"], config["codigo_destino"])

with st.container(border=True):
    col_titulo, col_ojo = st.columns([3, 1.6])
    col_titulo.markdown("**Frase a pronunciar:**" if es_aprendiendo_ingles else "**Phrase to pronounce:**")
    ver_traduccion = col_ojo.toggle(
        "Traducción" if es_aprendiendo_ingles else "Translation",
        value=True
    )

    st.markdown(f"### \"{frase_objetivo}\"")

    if ver_traduccion:
        st.info(f"{config['bandera_destino']} {traduccion}")
    else:
        oculto_txt = "*[ Traducción oculta ]*" if es_aprendiendo_ingles else "*[ Translation hidden ]*"
        st.caption(f"{config['bandera_destino']} {oculto_txt}")

# --- CONTROLES DE AUDIO Y SIGUIENTE FRASE ---
col_audio, col_sig = st.columns([3, 1.2])

with col_audio:
    codigo_voz = config["voces"][voz_elegida]
    audio_mp3 = obtener_audio_referencia(frase_objetivo, codigo_voz, velocidad_elegida)
    st.audio(audio_mp3, format="audio/mp3")

with col_sig:
    btn_txt = "⏭️ Siguiente" if es_aprendiendo_ingles else "⏭️ Next"
    st.button(btn_txt, on_click=cambiar_frase, use_container_width=True)

# --- GRABACIÓN Y EVALUACIÓN ---
st.markdown("### 🎤 Tu turno" if es_aprendiendo_ingles else "### 🎤 Your turn")
prompt_mic = (
    "Presiona el micrófono, lee la frase y detén la grabación:"
    if es_aprendiendo_ingles else
    "Press the microphone, read the phrase, and stop recording:"
)
audio_grabado = st.audio_input(
    prompt_mic,
    key=f"mic_{st.session_state.contador_grabacion}"
)

if audio_grabado is not None:
    spinner_txt = "Analizando pronunciación..." if es_aprendiendo_ingles else "Analyzing pronunciation..."
    with st.spinner(spinner_txt):
        reconocedor = sr.Recognizer()
        try:
            bytes_audio = audio_grabado.read()
            with sr.AudioFile(io.BytesIO(bytes_audio)) as fuente:
                datos_voz = reconocedor.record(fuente)
                texto_usuario = reconocedor.recognize_google(datos_voz, language=config["codigo_stt"])

            puntaje = SequenceMatcher(
                None, limpiar_texto(frase_objetivo), limpiar_texto(texto_usuario)
            ).ratio() * 100

            exito, mensaje_palabras = analizar_palabras(frase_objetivo, texto_usuario, es_aprendiendo_ingles)

            with st.container(border=True):
                lbl_entendido = "Lo que entendí:" if es_aprendiendo_ingles else "What I heard:"
                lbl_precision = "Precisión" if es_aprendiendo_ingles else "Accuracy"
                st.write(f"**{lbl_entendido}** \"{texto_usuario}\"")
                st.metric(lbl_precision, f"{puntaje:.1f}%")
                if exito:
                    st.success(mensaje_palabras)
                else:
                    st.warning(mensaje_palabras)

        except sr.UnknownValueError:
            err_voz = (
                "❌ No se entendió el audio. Habla más cerca del micrófono."
                if es_aprendiendo_ingles else
                "❌ Could not understand audio. Please speak closer to the microphone."
            )
            st.error(err_voz)
        except sr.RequestError:
            err_red = (
                "⚠️ Error de conexión con el servicio de reconocimiento."
                if es_aprendiendo_ingles else
                "⚠️ Connection error with speech recognition service."
            )
            st.error(err_red)
