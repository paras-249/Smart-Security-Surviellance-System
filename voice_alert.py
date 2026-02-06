import pyttsx3
from gtts import gTTS
from playsound import playsound
import os
import time

def speak_alert(threat_type, lang="en"):
    # Define messages per threat type and language
    messages = {
        "danger_object": {
            "en": "Warning: Dangerous item detected. Emergency protocols initiated.",
            "hi": "चेतावनी: खतरनाक वस्तु पाई गई है। आपातकालीन प्रक्रिया शुरू की गई है।",
            "mr": "इशारा: धोकादायक वस्तू आढळली आहे. आपत्कालीन उपाययोजना सुरू केली आहे."
        },
        "unknown_person": {
            "en": "Unrecognized individual detected. Surveillance activated.",
            "hi": "अज्ञात व्यक्ति का पता चला है। निगरानी प्रणाली सक्रिय की गई है।",
            "mr": "अपरिचित व्यक्ती आढळली आहे. देखरेख प्रणाली सक्रिय केली आहे."
        },
        "combined": {
            "en": "Multiple threats detected. Security response activated.",
            "hi": "कई खतरे पाए गए हैं। सुरक्षा प्रतिक्रिया सक्रिय की गई है।",
            "mr": "अनेक धोके आढळले आहेत. सुरक्षा प्रतिसाद सक्रिय केला आहे."
        },
        "default": {
            "en": "Security alert triggered.",
            "hi": "सुरक्षा चेतावनी सक्रिय की गई है।",
            "mr": "सुरक्षा इशारा सक्रिय झाला आहे."
        }
    }

    # Select appropriate message
    if threat_type in messages:
        message = messages[threat_type].get(lang, messages[threat_type]["en"])
    else:
        message = messages["default"].get(lang, messages["default"]["en"])

    try:
        if lang == "en":
            # Use pyttsx3 for English (offline)
            engine = pyttsx3.init()
            engine.setProperty('rate', 150)
            engine.setProperty('volume', 1.0)
            engine.say(message)
            engine.runAndWait()
        else:
            # Use gTTS for Hindi or Marathi (online)
            filename = f"alert_{int(time.time())}.mp3"
            tts = gTTS(text=message, lang=lang)
            tts.save(filename)
            playsound(filename, block=False)
            time.sleep(1.5)  # Allow playback to start before deleting
            os.remove(filename)
    except Exception as e:
        print(f"[Voice Alert] Error: {e}")