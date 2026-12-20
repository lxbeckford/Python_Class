# -*- coding: utf-8 -*-
"""
Created on Sun Oct 11 14:00:49 2026

@author: User
"""

#Command processing

def calculate():
    try:
        a = float(input("1st nummer?: "))
        b = float(input("2st nummer?: "))
        answer = a+b
        return f"The answer is  {answer:g}"
    except ValueError:
        return " Please enter valid number."
    
    
def get_time_info():
    return " I can tell the time soon!"

def tell_joke():
    return "Why do programmers love python? It has great snakes!"

def process_command(command):
    command = command.lower()
    if command == "hello":
        return "hello Sir, how can i help you today?"
    
    elif command == "joke":
        return tell_joke()
    
    elif command == "time":
        return get_time_info()
    
    elif command =="calculate":
        return calculate
    
    else:
        return "sorry, i dont know that command yet"
    
print("liam Jarvis:online")

while True:
    command = input("You: ")
    if command.lower() == "exit":
        print("Jarvis Goodbye")
        break
    
    response = process_command(command)
    print("Jarvis:", response)