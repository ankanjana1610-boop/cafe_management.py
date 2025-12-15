# from email.mime import audio
# from os import name
from flask import request
import speech_recognition as sr
import pyttsx3
import webbrowser
import musiclibrary
r=sr.Recognizer()
engine=pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def processCommand(c):
    if 'open google' in c.lower:
        webbrowser.open('https://google.com')
    elif 'open youtube' in c.lower:
        webbrowser.open('https://youtube.com')
    elif c.lower().startswith('play'):
        song=c.lower().split('')[1]
        link= musiclibrary.music[song]
        webbrowser.open(link)
if __name__=='__main__':
    speak('Initializing Jarvis.....')
    #obtain audio from the miophone
    while True:
        with sr.Microphone() as source:
            print('Listening...')
            audio=r.listen(source, timeout=2, phrase_time_limit=2)
        #recognise spee using sphinx
        print('recognizing...')
        try:
            with sr.Microphone() as source:
                    print('Jarvis active...')
                    audio=r.listen(source, timeout=2, phrase_time_limit=2)
            command=r.recognize_google(audio)
            processCommand(command)
            if (command.lower()=='Jarvis'):
                print('Ya')
                with sr.Microphone() as source:
                    print('Jarvis active...')
                    audio=r.listen(source)
        except Exception as e:
            print('error{0}'.format(e))
           