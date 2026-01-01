#dictionaries ---> key-value pairs
student = {'Name': 'Himanshu', 'Age': 18, 'Courses': ['Math', 'CompSci', 'Physics']}   #NOTE: defining a dict
student['phone'] = '555-5555'   #NOTE: adding values to a dict
#student['Name'] = 'Yash'   #NOTE: initializing older value with a new value will replace the older one
#print(student)
#print(student['Name'])   #NOTE: accessing values using keys
#print(student['Courses'])
#print(student['Phone'])   #NOTE: gives 'Key error' b/c key doesn't exist

#NOTE: if we want 'None' instead of 'Key error', we use get() method
print(student.get('Name'))
print(student.get('Phone'))

#NOTE: to set a default value other than 'None', we write:
print(student.get('Phone', 'Not Found'))

student.update({'Name': 'Gola', 'Email': 'xyz@pqr.com'})   #NOTE: update() function helps update value in the dict
#print(student)

del student['phone']   #NOTE: del keyword is used to delete a given key-value pair
print(student)

email = student.pop('Email')   #NOTE: pop() function is also used to delete a key-value pair but it helps us store the value in a new variable for later use
print(student)
print(email)

print(len(student))   #NOTE: len() gives us the no. of keys in a dict
print(student.keys())   #NOTE: keys() shows us all the keys
print(student.values())   #NOTE: values() shows us all the values
print(student.items())  #NOTE: items() shows us the key-value pair together

for key, value in student.items():   #NOTE: to loop through the key-value pairs and print them together
    print(key, value, sep = ': ')