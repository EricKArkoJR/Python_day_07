import random
names_strings = input("Give me everybody's names, separated by a comma. ")
names = names_strings.split(", ")

num_items = len(names)

random_choice = random.randint(0, num_items -1 )
person_who_wil_pay= names[random_choice]
print(person_who_wil_pay + " " + "is going to buy the meal today.")

