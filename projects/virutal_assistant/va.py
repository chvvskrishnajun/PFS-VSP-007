'''
#First we will understand how to get Speech recognizes-->TTs-->gTTs
#pip install gTTS
#pip install playsound==1.2.2
#step1.Text to speech and play the audio directly
import gtts
import playsound
from gtts import gTTS
#text=gTTS("pfs-vsp-chvvskrishnarjun")
#print(text)
#text.save("hello.mp3")
#now we want to change language
text=gTTS("pfs-vsp",lang='fr',tld='fr')
text.save("audio.mp3")
playsound.playsound("audio.mp3")
import speech_recognition as sr
def speak():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("hello speak")
        audio=r.listen(source)
    #now we cam give out input
    data =""
    #now we will give our exception block(try,except)
    try:
        data=r.recognize_google(audio,language="en-US")
        print("you said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.RequestError as e:
        print("request falled")
    #return data
    tts =gTTS(data)
    tts.save("first.mp3")
    playsound.playsound("first.mp3")
speak()
'''
#Based on above TTS and STT we create funtions
#1)Listen-->recognize voice and text will be given as output(STT)
#2)Respond-->We use gTTS and playsound to hear back(TTS)
#3)Actions for your Assistant--->Coversation,Greetings,Time
#4)open Browser and open google maps,send mail to user...
import webbrowser
from gtts import gTTS
import speech_recognition as sr
import playsound
import os
import time
import re  #regular expressions
import uuid  #universal unique identifier...
import smtplib
#first lets make our voice to  be recognized

def listen():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("hello speak")
        audio=r.listen(source)
    #now we cam give out input
    data =""
    #now we will give our exception block(try,except)
    try:
        data=r.recognize_google(audio,language="en-US")
        print("you said:"+data)
    except sr.UnknownValueError:
        print("I cannot hear you speak louder")
    except sr.RequestError as e:
        print("request falled")
    return data

#now we will create respond function
def respond(String):
    print(String)
    tts = gTTS(String)
    tts.save("speech.mp3")
    filename="SPeech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
#we will start giving actions to it
def jarvis(data):
    """Give your actions"""
    if "how are you" in data:
        listening=True
        respond("Iam good and doing well")
    if "What are your plans" in data:
        listening=True
        respond("Doing well need to aim for a good weight")
    if "time" in data:
        listening =True
        respond(time.ctime())
    elif "open google" in data.casefold():
        listening=True
        url="https://www.google.com"
        reg_ex = re.search("open google(.*)",data)
        if reg_ex:
            sub=reg_ex.group(1)
            print(sub)
            url= url + "r/"
        webbrowser.open(url)
        respond("Success")
    elif "locate" in data.casefold():
        listening=True
        webbrowser.open("https://www.google.com/maps/search/"+data.replace("locate",""))
        result="Located"
        respond("Located {}".format(data.replace("locate","")))
    elif "send email " in data:
        listening=True
        respond("Whom should i send email to?")
        to = listen()
        edit = {"hello":"vvsk2@gmail.com",
                "user":"vvskch1@gmail.com"}
        toaddr = edict[to]
        respon("What is the Subject?")
        subject = listen()
        respond("what should I tell that person?")
        message=listen()
        content = "Subject:{}\n\n{}".format(subject,message)
        mail=smtplib.SMTP("smtp.gmail.com",587)
        mail.starttls()
        mail.login("vvsk2@gmail.com","fsae qdig kesw mhff")#give app password
        mail.sendmail("vvskch1@gmail.com",toaddr,content)
        mail.close()
        respond("Mail sent")
    elif "stop talking"in data:
        listening=False
        respond("Okay be calm donot shout take care good bye")
    try:
        return listening
    except UnboundLocalError:
        print("Time out...")
listening =True
while listening==True:
    data=listen()
    listening = jarvis(data)
jarvis(data)
jarvis(data)
