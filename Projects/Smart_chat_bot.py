print("Namste Welcome To the Rule Based Chat bot");
print("You can ask me basic Question? Type bye to Exit from the bot")
import datetime
import time
name=input("Emter your name: ")
presenthour=datetime.datetime.now().hour;
if 5<=presenthour<=11:
    print("Good Morning!",name)
elif 12 <=presenthour<=17:
    print("Good afternoon!",name)
elif 18<= presenthour<=20:
    print("Good Evening!",name)
else:
    print("Good Night!",name)            


# chat bot memory creation
response={
    "hello":'Hi Welcome! How are you today ?',
    "how are you?":'I am Very fine Thank you',
    "who are you?":'I am Smart Chat bot ',
    "what can you do for me?":'Anything you wanted to do',
    "can you play a song for me?":'which are songs do you want me to be played. ',
    "happy":'GREAT TO HEAR THAT'
}


def getResponseBot(userinput):
    ques1=userinput.lower();
    for i in response:
        if i in ques1 :
            return response[i];
    return "I am not able to tell that yet. I am still in learning mode";

while True:
    ques=input("Type your Query: ")
    reply=getResponseBot(ques)
    if(ques=='bye'):
        time.sleep(1)
        print("BOT:chat is closed");
        break;
    else:
        time.sleep(1);
        print("BOT: ",reply);




