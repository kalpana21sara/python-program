temperature = int(input("what is the tempearature in your area (This is for Indian standards.):"))

if temperature < 25:
    print("Wear a jacket")

else:
    print("Wear a t-shirt")

raining = str(input("Is it raining?(Yes or No):"))

if raining == "Yes"  :
    print("Take a umbrella")

elif raining == "No":
    print("Dont take a umbrella")

else :
    print("Error: It said yes or no but you said something else")

wind_speed =  int( input("What is the wind speed:"))

if wind_speed > 30:
    print("It is a windy day today")

elif wind_speed > 60:
    print("DO NOT GO OUT")

elif wind_speed < 30:
    print("The wind is moderate")

else: 
    print("Error: You are using text or special symobols")

puddles = str(input("Are there puddles(Yes or No):"))

if puddles == "Yes":
    print("Wear Boots")

elif puddles == "No":
    print("Wear Boots")

else:
    print("Error:Please paste the correct text.")

print("======Stuff for todays weather!!!!=====")
print("Temperature:", temperature)
print("Is it raining:", raining)
print("Wind speed:", wind_speed)
print("Are there puddles:", puddles)