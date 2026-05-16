print("Hello! I am AIBot.What's your name? :")
name = input()
print(f"nice to meet u,{name}!")
print("How are u feeling today? (good/bad)")
mood = input().lower()

if mood == "good":
    print("I am glad to hear that!")
elif mood == "bad":
    print("I'm soory to hear that.Hope things get better soon.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

print("Do  u like coding ? (yes or no)")
coding = input().lower()

if coding == "yes":
    print("Nice to hear that and stay hard do practice because practice makes the man perfect and dont spend much time on screen because it would be harmful for u")
elif coding == "no":
    print("Ok then its fine but doing coding is much better than playing games")
else:
    print("Try to make it more easy by taking hindi coding tutorials ")
print("What's ur favorite color?")
Color = input()
print("What's your favorite hobby?")
hoobby = input()
print("In which school are u studying currently?")
school = input()
print("In which grade u are studying currently?")
grade = input()
print(f"It was nice chatting with u {name}. Goodbye!")