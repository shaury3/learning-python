#if - elif - else
language = 'Java'
if language == 'Python':   #NOTE: '==' operator is used for checking equality 
    print('Language is Python')
elif language == 'Java':
    print('Language is Java')
elif language == 'JavaScript':
    print('Language is JavaScript')
else:
    print('No match')

#NOTE: py doesn't have switch case as if - elif - else statements can do it already
    
#--------------------------------------------------------------------------------------------------------------------
    
#booleans
user = 'Admin'
logged_in = False
if user == 'Admin' and logged_in:   #NOTE: 'and' checks for both true conditions, whereas, 'or' checks for either one to be true
    print('Admin Page')
else:
    print('Bad Creds')


if not logged_in:   #NOTE: 'not' changes the boolean value to opposite
    print('Welcome')
else:
    print('Please login')


#NOTE: 'is'(Identity Object) is used to check if two objects in memory are the same, for ex.,
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)   #true
print(id(a))   #NOTE: id() function gives the address of a stored value
print(id(b))
print(a is b)   #false

#NOTE: if b=a, then id(a) = id(b) and (a is b) ---> true

#NOTE: things that evaluate to false
# None
# Zero of any numeric type
# Any empty sequence, for ex., '', (), []
# Any empty mapping, for ex., {}(an empty dict)