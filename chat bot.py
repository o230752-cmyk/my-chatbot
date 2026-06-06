import datetime
import random
time=datetime.datetime.now()
data={
    "hi":"hi please enter exit to end chat",
    "how are you":"i am fine thanks for your concent",
    "who are you":"i am NEXUS chatbot",
    "who created you":"I was created by akhil",
    "can you do math":"yes please use word calculate for that",
    "whats your language":"i run on base of python",
    "what is your name":"NEXUS 1.0 CHATBOT",
    "can you show time":"ASK time please",
    "good morning ":"good morning have a great day",
    "good night":"good night ! sleep well",
    "bye":"good bye enter exit to end chat",
    "what is time":time,
    

}
jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "Why did the Python programmer wear glasses? Because they couldn't C.",
    "Why don't scientists trust atoms? Because they make up everything.",
    "Teacher: If I have 5 chocolates and give you 2, how many do I have left? Student: 5. I don't share my chocolates!"
]

quotes = [
    "Success is the sum of small efforts repeated day in and day out. — Robert Collier",
    "The future depends on what you do today. — Mahatma Gandhi",
    "Believe you can and you're halfway there. — Theodore Roosevelt",
    "Dream big and dare to fail. — Norman Vaughan",
    "The best way to predict the future is to create it. — Peter Drucker",
    "Do one thing every day that scares you. — Eleanor Roosevelt",
    "Your only limit is your mind.",
    "Stay hungry, stay foolish. — Steve Jobs"
]
print("==========NEXUS CHATBOT===========")

while (True):
    user=input("USER    : ")

    if "tell me joke" in user:
        print("CHATBOT : ",random.choice(jokes))
    elif "tell me quote" in user:
        print("CHATBOT : ",random.choice(quotes))
    elif "time" in user.lower():
        print("CHATBOT : ",time)
    elif "exit"  in user.lower():
        print("CHATBOT : bye")
        break
    elif user.lower() in data:
        print("CHATBOT : ",data[user])
    elif "calculate" in user.lower():
       ex=user.replace("calculate","").strip()
       result=eval(ex)
       print("CHATBOT  :Result is {}".format(result))
    elif "create a file" in user.lower():
         print("CHATBOT  :enter the file name only")
    elif ".txt" or ".json" in user.lower():
         f=open(user,"w+")
         print("CHATBOT :FILE created")
    elif ".py" or ".csv" in user.lower():
         f=open(user,"w+")
         print("CHATBOT :FILE created")
    elif ".xlsx" or ".html" in user.lower():
         f=open(user,"w+")
         print("CHATBOT :FILE created")

    else:
        print("CHATBOT  :i don t  have that info ")
        print("          please enter input properly")
    
