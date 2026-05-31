# # MEGA PROJECT 1 - JARVIS (FINAL STABLE VERSION)

# import speech_recognition as sr
# import webbrowser
# import time
# import requests
# # import musiclibraryps
# import asyncio
# import edge_tts
# import tempfile
# import os


# # ------------------ INITIAL SETUP ------------------

# recognizer = sr.Recognizer()
# mic = sr.Microphone()

# newsapi = "e134a4e5058b49faaf8884ee8fa40358"


# # ------------------ NEURAL SPEAK FUNCTION ------------------

# async def speak_async(text):
#     fd, path = tempfile.mkstemp(suffix=".mp3")
#     os.close(fd)

#     try:
#         await edge_tts.Communicate(
#             text,
#             voice="en-IN-PrabhatNeural"
#         ).save(path)

#         # Proper MP3 playback using default Windows player
#         os.system(f'start /min wmplayer "{path}"')
#         time.sleep(2)  # wait before deleting

#     finally:
#         if os.path.exists(path):
#             os.remove(path)


# def speak(text):
#     asyncio.run(speak_async(text))
#     time.sleep(0.5)


# # ------------------ COMMAND PROCESSOR ------------------

# def processCommand(command):

#     command = command.lower()

#     if 'open google' in command:
#         speak("Opening Google")
#         webbrowser.open("https://google.com")

#     elif 'open youtube' in command:
#         speak("Opening YouTube")
#         webbrowser.open("https://youtube.com")

#     elif 'news' in command:
#         speak("Here are the top headlines")

#         url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
#         r = requests.get(url)

#         if r.status_code == 200:
#             data = r.json()
#             articles = data.get("articles", [])

#             for article in articles[:5]:
#                 title = article.get("title")
#                 print("Headline:", title)
#                 speak(title)

#         else:
#             speak("Sorry, I could not fetch the news.")

#         speak("That was the latest news.")

#     else:
#       S  speak("Sorry, I did not understand that command.")


# # ------------------ MAIN PROGRAM ------------------

# if __name__ == "__main__":

#     speak("Initializing Jarvis")
#     time.sleep(1)

#     while True:
#         try:
#             with mic as source:
#                 recognizer.adjust_for_ambient_noise(source, duration=0.5)

#                 print("Listening for wake word...")
#                 audio = recognizer.listen(source)
#                 word = recognizer.recognize_google(audio)
#                 print("You said:", word)

#                 if "jarvis" in word.lower():
#                     speak("Hello Sir, how may I help you?")

#                     print("Listening for command...")
#                     audio = recognizer.listen(source)
#                     command = recognizer.recognize_google(audio)
#                     print("Command received:", command)

#                     processCommand(command)

#         except Exception as e:
#             print("Error:", e)


# MEGA PROJECT 1 - jARVIS
# import speech_recognition as sr
# import webbrowser
# import pyttsx3
# import time
# from clientps import ask_ai
# import musiclibraryps
# import requests
# import threading

# # e134a4e5058b49faaf8884ee8fa40358
# # https://newsapi.org/v2/top-headlines?country=us&apiKey=e134a4e5058b49faaf8884ee8fa40358
# recognizer = sr.Recognizer()

# # engine = pyttsx3.init()

# # engine = pyttsx3.init("sapi5")
# # engine.setProperty('volume', 1.0)
# # engine.setProperty('rate',170)
# # voices = engine.getProperty('voices')
# # engine.setProperty('voice', voices[0].id)
# newsapi = "e134a4e5058b49faaf8884ee8fa40358"

# def speak(text):
#  def run():
#         local_engine = pyttsx3.init("sapi5")
#         local_engine.setProperty('volume', 1.0)
#         local_engine.setProperty('rate', 170)
#         voices = local_engine.getProperty('voices')
#         local_engine.setProperty('voice', voices[0].id)
#         local_engine.say(text)
#         local_engine.runAndWait()
#         local_engine.stop()

#  t = threading.Thread(target=run)
#  t.start()

 
# def processCommand(c):
#   c = c.lower()
#   if 'open google' in c.lower():
#     webbrowser.open("https://google.com")
#     speak('Opening Google')
#   elif 'open facebook' in c.lower():
#     webbrowser.open("https://facebook.com") 
#     speak('Opening Facebook') 
#   elif 'open youtube' in c.lower():
#     webbrowser.open("https://youtube.com")
#     speak('Opening Youtube')
#   elif 'open chisel' in c.lower():
#     webbrowser.open("https://chizel.in")
#     speak('Opening Chisel')

#   elif c.lower().startswith("play"):
#     song = c.lower().split(" ")[1]
#     link = musiclibraryps.music[song]  
#     webbrowser.open(link)
#     speak(f'Opening {song}')

#   elif 'news' in c:
#         speak("Here are the top headlines")
#         time.sleep(1)

#         url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
#         r = requests.get(url)

#         if r.status_code == 200:
#             data = r.json()
#             articles = data.get("articles", [])

#             for article in articles[:5]:
#                 title = article.get("title")
#                 print("Headline:", title)
#                 speak(title)
#                 time.sleep(1)

#         else:
#             speak("Sorry, I could not fetch the news.")

#         speak("That was the latest news.")
#         time.sleep(2)

#   else:
#         # LET OPEN AI HANDLE FROM HERE
#          reply = ask_ai(c)
#          speak(reply)
 
# # <<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<<>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>


# if __name__ == "__main__":
#    speak('Initializing Jarvis..........')
#    time.sleep(2)
#    while True:
#     # Listen for the wake word (JARVIS)
#     # obtain audio from the microphone
#     #  r = sr.Recognizer()
  

     
#      print('Recognizing.....')
# # recognize speech using Sphinx
#      try:
#        with sr.Microphone() as source:
#          recognizer.adjust_for_ambient_noise(source, duration=0.5)
#          print("Listening")
#          audio = recognizer.listen(source,timeout=5)

#        word = recognizer.recognize_google(audio)
#        print('You said:',word)

#       #  WAKING JARVIS
#        if 'jarvis' in word.lower():
#          time.sleep(2)
#          speak('Hello Sir How May I Help You')
#         #  time.sleep(2)
#          print("Jarvis Active!......")

#         #  Listen for our command
#          with sr.Microphone() as source:
#            recognizer.adjust_for_ambient_noise(source, duration=0.5)
#            audio = recognizer.listen(source)
          
#          command = recognizer.recognize_google(audio)
#          print("Command received:", command)
         

#          processCommand(command)
#          time.sleep(2)

#          print(command)
#      except Exception as e:
#       print("Error; {0}".format(e))
  


'''

Package            Version
------------------ ---------
aiohappyeyeballs   2.6.1
aiohttp            3.13.3
aiosignal          1.4.0
annotated-types    0.7.0
anyio              4.12.1
asyncio            4.0.0
attrs              25.4.0
certifi            2026.2.25
cffi               2.0.0
charset-normalizer 3.4.4
colorama           0.4.6
comtypes           1.4.16
distro             1.9.0
edge-tts           7.2.7
frozenlist         1.8.0
h11                0.16.0
httpcore           1.0.9
httpx              0.28.1
idna               3.11
jiter              0.13.0
multidict          6.7.1
openai             2.24.0
pip                26.0.1
pocketsphinx       5.0.4
propcache          0.4.1
PyAudio            0.2.14
pycparser          3.0
pydantic           2.12.5
pydantic_core      2.41.5
pypiwin32          223
pyttsx3            2.99
pywin32            311
requests           2.32.5
setuptools         65.5.0
simpleaudio        1.0.4
sniffio            1.3.1
sounddevice        0.5.5
SpeechRecognition  3.14.5
tabulate           0.9.0
tqdm               4.67.3
typing_extensions  4.15.0
typing-inspection  0.4.2
urllib3            2.6.3
yarl               1.23.0
'''
