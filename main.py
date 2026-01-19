# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.
# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.

import streamlit as st
import speech_recognition as sr
import os


def transcribe_speech(api_choice, language):
    r = sr.Recognizer()

    with sr.Microphone() as source:
        r.adjust_for_ambient_noise(source, duration=1)
        st.info("Écoute en cours... Parlez maintenant.")

        try:
            # On écoute avec un timeout pour éviter que l'app ne bloque indéfiniment
            audio_text = r.listen(source, timeout=5, phrase_time_limit=10)
            st.info("Transcription...")

            # Choix de l'API
            if api_choice == "Google Speech Recognition":
                return r.recognize_google(audio_text, language=language)
            elif api_choice == "Sphinx (Offline)":
                return r.recognize_sphinx(audio_text, language=language)
        except sr.WaitTimeoutError:
            return "Erreur : Le temps d'attente est écoulé. Personne n'a parlé."
        except sr.UnknownValueError:
            return "Erreur : L'API n'a pas pu comprendre l'audio."
        except sr.RequestError as e:
            return f"Erreur : Impossible de contacter le service ; {e}"
        except Exception as e:
            return f"Une erreur inattendue est survenue : {e}"

def main():
    st.set_page_config(page_title="Speech Recognition Pro")
    st.title("🎙️ Application de Reconnaissance Vocale")
    st.sidebar.header("Paramètres")
    api_choice = st.sidebar.selectbox(
        "Choisir l'API",
        ["Google Speech Recognition", "Sphinx (Offline)"]
    )
    lang_choice = st.sidebar.selectbox(
        "Langue",
        [("Français", "fr-FR"), ("English", "en-US"), ("Español", "es-ES")],
        format_func=lambda x: x[0]
    )
    col1, col2 = st.columns(2)
    with col1:
        start_button = st.button("Démarrer l'enregistrement")

    with col2:
        # La mise en pause dans Streamlit est simulée par l'arrêt de l'exécution
        stop_button = st.button("Arrêter/Pause")

    if start_button:
        result = transcribe_speech(api_choice, lang_choice[1])
        st.session_state['transcription'] = result
    if 'transcription' in st.session_state:
        st.subheader("Transcription :")
        text_area = st.text_area("Texte transcrit", st.session_state['transcription'], height=150)
        if st.button("Enregistrer dans un fichier .txt"):
            with open("transcription.txt", "w", encoding="utf-8") as f:
                f.write(text_area)
            st.success("Fichier enregistré sous 'transcription.txt'")

if __name__ == "__main__":
    main()