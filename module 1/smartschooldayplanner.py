print("-----Smart school day planner----")

print("Answer 3 quick question!\n")

days = input("What day is it?(monday-sunday):").strip().capitalize()
weather = input("What weather is it?(rainy/sunny/cloudy):").strip().lower()
homework = input("Is your homework done?(Yes/no):").strip().lower()


print(f"=====your plan for today/{days}=====")

print("-" * 35)

if days in ( "saturday", "sunday"):
    print("Day type: Enjoy your free time!")

elif days == "monday":
    print("Day type: first day of the week, pack your weekly planner!")

elif days == "friday":
    print("Last school day, return the library books today!")

elif days in ("tuesday", "wednesday", "thursday"):
    print("Regular school day, stay focuse!")

if weather == "sunny" and homework == "yes":
    print("After school head to the park--Homework is done and weather is great!")

elif weather == "rainy" or weather == "cloudy":
    print("Pro tip: pack a umbrella in the bag as the weather may get wet")

elif  not(homework == "Yes"):
    print("Pro tip:Do the homework first before going outside to avoid geting scolded")

else: 
    print("Error you have printed something else")

if weather == "rainy" and not(homework == "yes"):
    print("Stay in and do your homework or do the homework and go out with an umbrella")

elif weather == "sunny" and homework == "yes" and not(days in ( "saturday", "sunday")):
    print("School day plan: Best school day ever and you are ready to go - you are prepared")

elif days in("saturday", "sunday") and weather == "sunny":
    print("Perfect weekend plan: go out and touch grass as its a great day!")

else:
    "Take it one step at a time, you got this"

print("Day plan complete")
print("Have a good day")