name = input("Enter your name: ")
gadget = input("Enter your favorite gadget: ")

agent_number = 7
speed_rating = 9.5
mission_count = 12
height = 1.65
is_active = True

print("name:", name, "-> type:", type(name))
print("gadget:", gadget, "-> type:", type(gadget))
print("agent number:", agent_number, "-> type:", type(agent_number))
print("speed rating:", speed_rating, "-> type:", type(speed_rating))
print("mission count:", mission_count, "-> type:", type(mission_count))
print("height:", height, "-> type:", type(height))
print("is active:", is_active, "-> type:", type(is_active))

agent_number_text = str(agent_number)
speed_rating_text = str(speed_rating)
mission_count_text = str(mission_count)
height_text = str(height)
is_active_text = str(is_active)

print("agent number text:", agent_number_text, "-> type:", type(agent_number_text))
print("speed rating text:", speed_rating_text, "-> type:", type(speed_rating_text))
print("mission count text:", mission_count_text, "-> type:", type(mission_count_text))
print("height text:", height_text, "-> type:", type(height_text))
print("is active text:", is_active_text, "-> type:", type(is_active_text))

first_three = name[0:3]
last_letter = name[-1]
code_name = first_three + last_letter

print("first three letters:", first_three)
print("last letter:", last_letter)
print("code name:", code_name)

reversed_gadget = gadget[::-1]
print("reversed gadget:", reversed_gadget)

