# English-trainer
Aprender Ingles Americano . Escuchando frases, repitiendolas y observar que tan precisa se esta pronunciando

# 🎙️ English Pronunciation Trainer (Web App)

Aplicación web interactiva diseñada para estudiantes de inglés (nivel intermedio) que permite practicar y evaluar la pronunciación mediante reconocimiento de voz, audio de referencia con voces neuronales y traducción instantánea al español. 

Al estar desarrollada con **Streamlit**, funciona directamente desde el navegador en **PC, Android o iPhone** sin necesidad de instalar programas adicionales en el dispositivo del usuario.

---

## ✨ Características Principales

* **Audio de referencia natural:** Generación de voz en tiempo real mediante voces neuronales estadounidenses (`en-US`), con opción para elegir entre 4 locutores distintos (femeninos y masculinos).
* **Control de velocidad:** Permite alternar la reproducción entre velocidad **Normal (1.0x)** y **Lento (0.7x)** para facilitar la comprensión auditiva.
* **Traducción integrada:** Muestra la traducción al español debajo de cada frase con un botón interruptor (*toggle*) para ocultarla o mostrarla durante la práctica.
* **Evaluación de pronunciación:** Graba la voz del estudiante desde el micrófono del navegador, calcula un porcentaje de precisión y señala exactamente qué palabras fueron omitidas o pronunciadas de forma poco clara.
* **Lecciones personalizables:** Carga frases desde el archivo local `frases.txt` o permite subir archivos `.txt` externos directamente desde la interfaz.

---

## 🛠️ Intérprete y Stack Tecnológico

* **Lenguaje / Intérprete:** Python **3.10 o superior** (probado y compatible con entornos virtuales `.venv` en Python 3.12 / 3.14).
* **Framework Web:** [Streamlit](https://streamlit.io) (interfaz adaptable a dispositivos móviles y captura de audio nativa con `st.audio_input`).
* **Síntesis de Voz (TTS):** `edge-tts` (voces neuronales de Microsoft Azure/Edge).
* **Reconocimiento de Voz (STT):** `SpeechRecognition` (motor de transcripción en inglés estadounidense `en-US`).
* **Traducción:** API gratuita de Google Translate (`urllib`) con respaldo automático mediante `deep-translator` (`MyMemoryTranslator`).

---

## 📋 Requerimientos del Sistema

1. **Intérprete de Python:** Tener instalado Python 3.10+ en el equipo de desarrollo.
2. **Conexión a Internet:** Necesaria para generar los audios neuronales, obtener las traducciones y procesar el reconocimiento de voz.
3. **Hardware:** Micrófono funcional y permisos de acceso al micrófono habilitados en el navegador web.
4. **Librerías de Python** (definidas en `requirements.txt`):
   * `streamlit`
   * `SpeechRecognition`
   * `edge-tts`
   * `deep-translator`

---

## 📂 Estructura del Proyecto

```text
Ingles-Web/
├── app.py              # Código principal de la aplicación web
├── frases.txt          # Banco de frases predeterminado (una frase por línea)
├── requirements.txt    # Dependencias necesarias para ejecutar el proyecto
└── README.md           # Documentación del proyecto
```

---

## 🚀 Instalación y Ejecución Local (VS Code)

1. **Clonar o abrir la carpeta del proyecto** en Visual Studio Code.
2. **Crear y activar un entorno virtual** en la terminal (`Ctrl + ñ`):
   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```
   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
3. **Instalar las dependencias requeridas:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Iniciar la aplicación:**
   ```bash
   streamlit run app.py
   ```
   La aplicación se abrirá automáticamente en tu navegador en la dirección `http://localhost:8501`.

---

## 📝 Formato para Archivos de Frases (`.txt`)

Puedes añadir tus propias lecciones editando `frases.txt` o subiendo un archivo `.txt` desde la barra lateral de la aplicación. Admite dos formatos (una frase por línea):

* **Traducción automática:**
  ```text
  Could you please tell me how to get to the nearest subway station?
  ```
* **Traducción manual personalizada** (separada por el símbolo `|`):
  ```text
  Break a leg! | ¡Mucha suerte!
  ```

---

## 🌐 Despliegue en la Nube (Uso en Celular)

Para compartir la aplicación mediante un enlace web público:
1. Sube los archivos `app.py`, `frases.txt`, `requirements.txt` y `README.md` a un repositorio en **GitHub**.
2. Inicia sesión en [Streamlit Community Cloud](https://streamlit.io), vincula el repositorio y selecciona `app.py` como archivo principal para desplegarlo gratuitamente.
