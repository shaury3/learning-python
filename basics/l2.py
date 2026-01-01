naam = input('Naam daalo: ')   #NOTE: input() is used to take user input in py
print("Tumra naam hai " + naam)

#NOTE: sep means separator and can be set to ' < ', ' > ', '\n', etc.

message = 'Hello World'

print(len(message))  #print length of string
print(message[7])

print(message[0:5])  #NOTE: here, first index is inclusive but second is not
print(message[:5])  #Also, message[:5] is same as message[0:5]

print(message[6:11])
print(message[6:])  #Similarly, message[6:] is same as message[6:11]

print(message.lower())  #to lowercase the string
print(message.upper())  #to capitalize the string

print(message.count('l'))  #NOTE: count() method takes string as an argument and counts the no. of times a string occurs
print(message.find("World"))  #NOTE: find() method finds the starting index position of the given string
print(message.find("Universe")) #NOTE: returns '-1' if the string is not found
new_message = message.replace('World', 'Universe')  #NOTE: to replace a string or part of a string, replace() method is used
print(new_message)  #make sure to store it into a new variable to print it 

greeting = 'Hello'
fName = 'Shaurya'
msg = '{}, {}. Welcome!'.format(greeting, fName)  #NOTE: another way of concatenating strings; {} is symbol for placeholder
print(msg)

msg1 = f'{greeting}, {fName.upper()}. Welcome!'  #NOTE: concept of 'fstrings'; basically new way of concatenating strings, and we can write code inside {} also
print(msg1)

#print(dir(fName))  #NOTE: using dir() method shows all the available atrributes and methods possible for applying on that variable
#print(help(str.lower))  #NOTE: help() method is used on a datatype and shows available methods for that datatype in a descriptive way