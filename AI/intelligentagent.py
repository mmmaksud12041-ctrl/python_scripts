#Develop a Python program to demonstrate the structure of an Inteligent Agent
# Map time of day to environment percept and decide light state
def Intelligent_agent(time):
    if time == "Morning":
        percept = "Daylight"
    elif time == "Noon" or time == "Afternoon":
        percept = "Daylight"
    elif time == "Night":
        percept = "No daylight"
    else:
        percept = "Daylight"

    # Turn lights ON when no daylight is perceived
    if percept == "Daylight":
        lights = "OFF"
    else:
        lights = "ON"
    print(f"Time of the day is {time} and lights are {lights}")
Intelligent_agent("Night")
