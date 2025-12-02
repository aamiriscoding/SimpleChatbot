from datetime import datetime, date
import random
from time import sleep
import requests
import os
from google import genai
import math

def get_bot_reply1(user_input):
    #API_KEY = "AIzaSyCzl9u0mW5HnRs3LW99Q3E4McIGIE_lpqk"
    API_KEY = "AIzaSyCpON25tNrz5EliR5B9BGrfI8yRM9q8zFo"
    ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

    url = f"{ENDPOINT}?key={API_KEY}"
    headers = {
        "Content-Type": "application/json"
    }
    data = {
        "contents": [
            {
                "parts": [{"text": user_input}]
            }
        ]
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        text = result.get("candidates", [{}])[0].get("content", {}).get("parts", [{}])[0].get("text")
        return text or False
    
    except requests.exceptions.RequestException as e:
        print("Error calling Gemini API:", e)
        return "Sorry, something went wrong."

def get_bot_reply(prompt):
    #os.environ["GOOGLE_API_KEY"] = "AIzaSyCzl9u0mW5HnRs3LW99Q3E4McIGIE_lpqk"
    os.environ["GOOGLE_API_KEY"] = "AIzaSyCpON25tNrz5EliR5B9BGrfI8yRM9q8zFo"
    client = genai.Client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text

def askAi(prompt, auto=True):
    if not auto:
        print("Request not defined.")
        inpt = input("Do you want to call Gemini api? (Y/N)\n=> ").lower().strip()
        if not inpt in ['yes', 'go ahead', 'y', 'sure', 'sure go ahead']:
            return "Ok, feel free to ask anything."
    print('Sending request to Gemini api...')
    prompt =  prompt + " Give answer in compact form in about 40 words."
    result = get_bot_reply1(prompt).rstrip('\n').replace('*', '')
    return result

def showHelp(inputList):
    return """\nHere's what I can do:\n
- Respond to greetings (e.g., 'hello', 'hi')
- Tell the current time (e.g., 'What is the time?')
- Tell today's day (e.g., 'What day is it today?')
- Do simple math (e.g., '10 plus 5', '8 divided by 2')
- Roll a Dice (e.g., 'roll a dice', 'enter dice mode')
- Pick a random number (e.g., 'pick a random number between 1 and 100')
- Tell the capital or currency of Countries.
- Recommend a movie based on your prefernece (e.g., 'suggest a movie')
- Save/Read/Delete your notes. (e.g., 'save something to my notes')
- Show this help message (e.g., 'help', 'what can you do?')
- Type 'exit' to quit"""

def greetUser(inputList):
    greetings = [
        "Hello! How can I help you today?",
        "Hi there! Need anything?",
        "Hey! What's up?",
    ]
    return random.choice(greetings)

def getTime(inputList):
    currentTime = datetime.now()
    timeResponse = currentTime.strftime("It's %I:%M %p.")
    return timeResponse

def getDay(inputList):
    day = date.today()
    dateResponse = day.strftime("Today is %A, %d %B, %Y.")
    return dateResponse

def calculate(inputList):
    trash = ['by','of','to','the']
    for word in trash:
        if word in inputList:
            inputList.remove(word)
    
    operations = ['plus', '+', 'minus', '-', 'times', 'multiplied', '*', 'divided', '/', 'power']
    operation = [op for op in operations if op in inputList][0]


    try:
        opIndex = inputList.index(operation)
        a = inputList[opIndex - 1]
        b = inputList[opIndex + 1]
    except:
        return "Invalid input. Give proper input."
    
    
    if operation in ['plus', '+']:
        result = eval(f"{a}+{b}")
    elif operation in ['minus', '-']:
        result = eval(f"{a}-{b}")
    elif operation in ['times', 'multiplied', '*']:
        result = eval(f"{a}*{b}")
    elif operation in ['divided', '/']:
        result = eval(f"{a}/{b}")
    elif operation in ['power']:
        result = eval(f"{a}**{b}")
    else:
        return 'This operation is not supported.'
        
    return f'{a} {operation} {b} is {result}.'

def unaryCalculate(inputList):
    if 'root' in inputList:
        inputList.remove("square")

    operations = ['root', 'square']
    operation = [op for op in operations if op in inputList][0]

    try:
        i = inputList.index("of")
        a = int(inputList[i+1])
    except:
        return "Invalid input. Give proper input."

    if operation in ['root']:
        result = math.sqrt(a)
    elif operation in ['square']:
        result = eval(f"{a}**{2}")
    else:
        pass
    return f"{operation.title()} of {a} is {result}."

def getRandomN(inputList):
    if 'to' in inputList:
        i = inputList.index('to')
    elif 'and' in inputList:
        i = inputList.index('and')
    else:
        return f"Enter upper limit and lower limit.\nFor e.g. '1 to 100' or '1 and 100."

    try:
        lowerLimit = int(inputList[i-1])
        upperLimit = int(inputList[i+1])
    except:
        return 'Please enter valid integer values.'
    
    n = random.randint(lowerLimit, upperLimit)
    return f'Okay, I choose {n}.'

def rollDice(inputList):
    mode = 'mode' in inputList
    
    if not mode:
        print("=> Rolling dice...")
        sleep(0.5)
        return f"You got {random.randint(1,6)}."
    
    print("Entered Dice Mode:\n- Press 'Enter' to roll dice.\n- Type 'exit' to leave dice mode.\n")
    while mode:
        if input().lower() == 'exit':
            break
        print("=> Rolling dice...")
        sleep(0.5)
        print(f"=> You got {random.randint(1,6)}.")

    return 'Dice mode exited successfully.'
    

def getCapital(inputList):
    inputCountry = " ".join(inputList).split("of")[1].strip()

    try:
        with open('countries.txt') as fh:
            data = fh.read().split('\n')
    except FileNotFoundError:
        print("'Countries.txt' file not found.")
        prompt = " ".join(inputList)
        return askAi(prompt)
        
    for item in data:
        item = item.split(", ")
        if inputCountry == item[0].lower():
            return f"The capital of {item[0].title()} is {item[1].title()}."
    return "Country not found in 'Countries.txt'."

def getCurrency(inputList):
    inputCountry = " ".join(inputList).split("of")[1].strip()

    try:
        with open('countries.txt') as fh:
            data = fh.read().split('\n')
    except FileNotFoundError:
        print("'Countries.txt' file not found.")
        prompt = " ".join(inputList)
        return askAi(prompt)
        
    for item in data:
        item = item.split(", ")
        if inputCountry == item[0].lower():
            return f"The currency of {item[0].title()} is {item[2].title()}."
        
    return "Country not found in 'Countries.txt'."

def getMovie(inputList):
    categories = ['adventure', 'sci-fi', 'horror', 'thriller', 'drama', 'comedy', 'mystery', 'fantasy', 'crime', 'action', 'romance']
    find = [genre for genre in inputList if genre.lower() in categories]
    
    try:
        with open('movies.txt') as fh:
            movies = fh.read().split('\n')
    except FileNotFoundError:
        print("'Movies.txt' file not found.")
        prompt = " ".join(inputList)
        return askAi(prompt)
        
    result = []

    for key in find:
        for movie in movies:
            
            if key.lower() in movie.lower():
                result.append(movie.split(", "))
                continue

    if result:
        movie = random.choice(result)
        response = [
            f"You should definetly watch {movie[0].upper()}. It's a {movie[1]} {movie[2]} movie released in {movie[3]} and directed by {movie[4]} with an iMdb rating of {movie[5]}.",
            f"Sure! {movie[0].title()} is a {movie[1]} {movie[2]} film from {movie[3]}, directed by {movie[4]}, with an IMDb rating of {movie[5]}.",
            f"Absolutely! You might enjoy {movie[0].title()}. It’s a {movie[1]} {movie[2]} from {movie[3]}, directed by {movie[4]}, rated {movie[5]} on IMDb.",
            f"I strongly suggest watching {movie[0].title()}. It is a {movie[1]} {movie[2]} film, released in {movie[3]}, directed by {movie[4]}, and holds an IMDb rating of {movie[5]}."
        ]
        return random.choice(response)
    else:
        prompt = " ".join(inputList)
        return askAi(prompt)

def handleNotes(inputList):
    
    if 'save' in inputList or 'add' in inputList:
        notesFile = open('notes.txt', 'a')
        msg = input("Okay. What to save?\n") + '\n'
        notesFile.write(msg)
        notesFile.close()
        return "Your note saved."

    if 'show' in inputList or 'check' in inputList:
        notesFile = open('notes.txt', 'r')
        allNotes = notesFile.read().split('\n')[:-1]
        notesFile.close()
        returnStr = ""
        if allNotes:
            returnStr += "Here are your notes: \n\n"
            for sr, note in enumerate(allNotes, start=1):
                returnStr += f"{sr}. {note}\n"
            return returnStr
        else:
            return "Looks like there is nothing in your notes."

    if 'clear' in inputList:
        index = [int(i) for i in inputList if i.isdigit()]
        index.sort(reverse=True)

        if index:
            with open("notes.txt")as fh:
                data = fh.readlines()
            for i in index:
                try:
                    data.pop(i-1)
                except:
                    pass
        else:
            data = []
        
        notesFile = open('notes.txt', 'w')
        notesFile.writelines(data)
        notesFile.close()

        if index:
            return "Note(s) cleared."
        
        return "All notes cleared."

    return "I am not sure what you're asking."

def aiMode(inputList):
    print("\nAI Only mode activated.\n")
    while True:
        inpt = input(" : ").lower().strip()
        if inpt in ["exit", "exit ai mode"]:
            return ("Ai mode exited successfully.")
        print("=> ", askAi(inpt))
        

keywords = {
    'greet': ['hi', 'hello', 'hey'],
    'currenttime': ['time'],
    'daytoday': ['day', 'today', 'date'],
    'calculation': ['plus', '+', 'minus', '-', 'times', 'multiplied', '*', 'divided', '/', 'power'],
    'unaryCalculate': ['root','square'],
    'randomN': ['choose', 'pick'],
    'rollDice': ['roll', 'dice'],
    'capital': ['capital'],
    'currency': ['currency'],
    'movie': ['movie', 'film', 'recommend'],
    'notes': ['notes', 'note', 'save', 'show'],
    'gemini': ['ai', 'gemini'],
    'help': ['help', 'can']
    }

action = {
    'greet': greetUser,
    'currenttime': getTime,
    'daytoday': getDay,
    'calculation': calculate,
    'unaryCalculate': unaryCalculate,
    'randomN': getRandomN,
    'rollDice': rollDice,
    'capital': getCapital,
    'currency': getCurrency,
    'movie': getMovie,
    'notes': handleNotes,
    'gemini': aiMode,
    'help': showHelp
    }

def checkInput(inputList):
    for key, triggers in keywords.items():
        if any(tuple(word in inputList for word in triggers)):
            return key
        
    return False

def getResponse(userInput):
    inputList = userInput.split(" ")
    
    actionKey = checkInput(inputList)
    if not actionKey:
        return askAi(userInput, False)

    return action[actionKey](inputList)

print("""Chatbot Started...
Enter 'help' to know more. Or ask anything.
""")
while True:
    userInput = input(" : ").strip().lower().replace("?","")
    if userInput in ['exit']:
        print('=> Thank you. Feel free to ask anything.')
        sleep(3)
        break
    
    print("=>", getResponse(userInput))
    print()
