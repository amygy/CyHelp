#CyHelp Project

#variable
cybersecurityBirthYear = 1970

#Greets user
print("Hello! I'm CyHelp.\n")

#variable to store user's name
userName = input("What's your name? ")
print()
print("Nice to meet you, " + userName + "!\n")

#Recounts start of Cybersecurity
todaysYear = input("What year is it? ")
timePassed = int(todaysYear) - cybersecurityBirthYear
print()
print("Wow! That means it has been " + str(timePassed) + " years" + " since Cybersecurity began!")

print("\nThe field of Cybersecurity started in the 1970s when more and more information started being stored on computer systems and networks!\n")

input("Press enter to continue.\n")

#Describes Cybersecurity
print("Cybersecurity is the practice of protecting computers, systems, networks, and data from digital threats.\n")

print("These people can be government, nations, companies, communities, organizations, and individuals.\n")

#Introduces CIA Triad
print("The CIA Triad is the model used to discuss cybersecurity. CIA stands for confidentiality, integrity, & availability.\n")

print("Would you like to learn about the CIA Triad?")

#variable
giveInfo = input("Type 'yes' or 'no'\n")

#Explains pillars of CIA Triad
#while loop, make sure everything inside of loop is indented
while giveInfo.lower() == "yes":
  print("\nWhat would you like to learn more about? Enter the lowercase letter of the following options: \na) confidentiality \nb) integrity \nc) availability \nd) none")

  #user input
  choice = input().lower()

  #if & elif loops
  if choice.lower() == 'a':
    print("\nConfidentiality makes sure data is private.\n")

  elif choice.lower() == 'b':
    print("\nIntegrity makes sure data has not been tampered with and can be trusted.\n")

  elif choice.lower() == 'c':
    print("\nAvailability makes sure authorized people can access the data.\n")

  elif choice.lower() == 'd':
   print("\nOkay. =^. .^=\n")
   break

  else:
   print("\nPlease choose one of the options.\n")
  
#Chatbot ends conversation
print("\nThanks for chatting with me, and I hope you learned something new!")