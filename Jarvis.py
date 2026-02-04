import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import webbrowser
import pywhatkit
import os
import pyautogui
import cv2

# Initialize text-to-speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 150) #speak speed
voices = engine.getProperty("voices")
engine.setProperty('voice' , voices[0].id) # 0 for male 1 for female



def speak(text):
    engine.say(text)
    engine.runAndWait()
    

def wish_me():
    hour = datetime.datetime.now().hour
    if hour < 12:
        speak("Good Morning Bhai")
    elif hour < 18:
        speak("Good Afternoon Bhai")
    else:
        speak("Good Evening Bhai")
    speak("Main Jarvis Hun, Batao Kya Karun?")


def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 0.7
        audio = r.listen(source , phrase_time_limit=6)
    try:
        print("Recognizing...")
        query = r.recognize_google(audio , language="eng-in")
        print(f"User Said: {query}")
    except Exception as e:
        print("Samaj nahi aya bhai, dobara bol bhai...")
        return "none"
    return query.lower()

if __name__ == "__main__":
    wish_me()
    while True:
        query = take_command()
        if query == "none":
            continue
        
        #wikipedia
        if 'wikipedia' in query:
            speak("Searching wikipedia")
            query = query.replace("wikipedia" , "")
            try:
                result = wikipedia.summary(query , sentences=2)
                speak("wikipedia se mili ye information")
                print(result)
                speak(result)
            except Exception:
                speak("wikipedia se nahi mili bhai")
        
        #play on youtube
        elif 'play' in query:
            song = query.replace("play" , "")
            speak(f"Playing{song}")
            pywhatkit.playonyt(song)
        
        #time
        elif 'time' in query:
            strtime = datetime.datetime.now().strftime("%I:%M %p")
            speak(f"Abhi ka time: {strtime}")
            print(strtime)
        
        # open websites
        elif "open youtube" in query:
            webbrowser.open("https://www.youtube.com")
        
        #Screenshot
        elif 'screenshot' in query or 'take screenshot' in query:
            speak("Screenshot le raha hun bhai")
            img = pyautogui.screenshot()
            file_name = "Jarvis_Screenshot.png"
            img.save(file_name)
            speak(f"Screenshot save ker diya bhai file name: {file_name}")
            print(f"Screenshot saved {file_name}")
            
        elif 'open camera' in query or 'take photo' in query:
            speak("Camera open ker raha hun bhai, muskarana mat bhoolna!")
            cam = cv2.VideoCapture(0)
            ret, frame = cam.read()
            if not ret:
                speak("Camera se photo nahi le paya bhai")
            else:
                file_name = "Jarvis_Photo.png"
                cv2.imwrite(file_name , frame)
                speak(f"Phote le li bhai .  file ka name: {file_name}")
                print(f"Photo Saved: {file_name}")
                cam.release()
                cv2.destroyAllWindows()
        
        # whatsapp message
        elif 'whatsapp' in query or 'send message' in query:
            try:
                speak("kis number per bhejna han bhai? country code ke sath batao")
                print("Example : ")
                number = input("Number: ")
                speak("kya message bhej na han bhai")
                message = input("Message:")
                speak("Message bhej raha hun bhai whatsapp par")
                pywhatkit.sendwhatmsg_instantly(number,message)
                speak("Message bhej diya bhai successfully!")
                webbrowser.open("https://web.whatsapp.com")
            except Exception as e:
                speak("Kuch problem han bhai, Whatsapp message nahi gaya")
                print(e)
                        
        #google
        elif 'open google' in query:
            speak("Google khool raha hun bhai")
            webbrowser.open("https://www.google.com") 
        
        #shutdonw pc
        # elif "shutdown" in query or 'pc down':
        #     speak("System shutdown ker raha hun")
        #     os.system('shutdown /s /t 5')
        #     break
        
        #exist jarvis
        elif 'thank you' in query or 'quit' in query:
            speak("Theek han bhai Phir milte hain")
            break
        
        else:
            speak("Samaj nahi aaya. Web Search Kaarun")
            webbrowser.open(f"https://www.google.com/search?q={query}")
    