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


# 🌐 Bilingual Pronunciation Trainer (Inglés ↔ Español)

Aplicación web interactiva diseñada para practicar y evaluar la pronunciación tanto en **inglés** (para hispanohablantes) como en **español** (para angloparlantes). Utiliza síntesis de voz neuronal, reconocimiento de voz en tiempo real y traducción bidireccional automática.

Al estar desarrollada con **Streamlit**, funciona directamente desde el navegador en **PC, Android o iPhone** sin necesidad de instalar programas adicionales en el dispositivo del estudiante.

---

## ✨ Características Principales

* **Modo Bilingüe Adaptable:** Selector en la barra lateral para alternar entre **Aprender Inglés (`en-US`)** y **Aprender Español (`es-MX` / `es-CO` / `es-ES`)**, ajustando automáticamente el idioma de la interfaz, las voces, la traducción y el motor de reconocimiento.
* **Voces Neuronales Naturales:** 4 locutores nativos por idioma (femeninos y masculinos) generados mediante `edge-tts`.
* **Control de Velocidad:** Permite escuchar la frase de referencia a velocidad **Normal (1.0x)** o **Lento (0.7x)** para distinguir mejor cada palabra.
* **Traducción Bidireccional con Interruptor:** Muestra la traducción debajo de la frase objetivo con un botón (*toggle*) para ocultarla o revelarla durante la práctica.
* **Evaluación de Pronunciación en Tiempo Real:** Graba la voz desde el micrófono del navegador, calcula el porcentaje de precisión y señala exactamente qué palabras fueron omitidas o pronunciadas de forma poco clara.
* **Lecciones Personalizables:** Carga frases desde archivos locales (`frases_en.txt` / `frases_es.txt`) o permite subir archivos `.txt` externos desde cualquier dispositivo.

---

## 🛠️ Intérprete y Stack Tecnológico

* **Lenguaje / Intérprete:** Python **3.10 o superior** (compatible con entornos virtuales `.venv` en Python 3.12 / 3.14).
* **Framework Web:** [Streamlit](https://streamlit.io) (interfaz adaptable a dispositivos móviles y captura de audio nativa con `st.audio_input`).
* **Síntesis de Voz (TTS):** `edge-tts` (voces neuronales en inglés estadounidense y español latino/español).
* **Reconocimiento de Voz (STT):** `SpeechRecognition` (transcripción en `en-US` y `es-MX`, conservando tildes y la letra `ñ`).
* **Traducción:** API gratuita de Google Translate (`urllib`) con respaldo automático mediante `deep-translator` (`MyMemoryTranslator`).

---

## 📋 Requerimientos del Sistema

1. **Intérprete de Python:** Tener instalado Python 3.10+ en el equipo de desarrollo.
2. **Conexión a Internet:** Necesaria para generar los audios neuronales, obtener traducciones y procesar el reconocimiento de voz.
3. **Hardware:** Micrófono funcional y permisos de acceso habilitados en el navegador web.
4. **Librerías de Python** (definidas en `requirements.txt`):
   * `streamlit`
   * `SpeechRecognition`
   * `edge-tts`
   * `deep-translator`

---

## 📂 Estructura del Proyecto

```text
Ingles-Web/
├── app.py              # Código principal de la aplicación web bilingüe
├── frases_en.txt       # (Opcional) Banco de frases en inglés
├── frases_es.txt       # (Opcional) Banco de frases en español
├── requirements.txt    # Dependencias necesarias para ejecutar el proyecto
├── .gitignore          # Exclusión de archivos temporales y entorno virtual
└── README.md           # Documentación del proyecto
```

---

## 🚀 Instalación y Ejecución Local (VS Code)

1. **Abrir la carpeta del proyecto** en Visual Studio Code.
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
   La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`.

---

## 📝 Formato para Archivos de Frases (`.txt`)

Puedes crear tus propias listas de estudio o subir un archivo `.txt` desde la barra lateral. Admite dos formatos (una frase por línea):

* **Traducción automática:**
  ```text
  Could you please tell me how to get to the nearest subway station?
  ```
* **Traducción manual personalizada** (separada por el símbolo `|`):
  ```text
  Break a leg! | ¡Mucha suerte!
  ```

---

## 🌐 Despliegue en la Nube (Streamlit Community Cloud)

Para compartir la aplicación con otros usuarios mediante un enlace web:
1. Sube los archivos del proyecto a un repositorio público en **GitHub**.
2. Inicia sesión en [share.streamlit.io](https://streamlit.io), vincula tu repositorio y selecciona `app.py` como archivo principal para desplegarlo gratuitamente.
