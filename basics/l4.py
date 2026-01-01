#lists
courses = ['History', 'Math', 'CompSci', 'Physics']
#print(len(courses))
#print(courses)  #NOTE: courses[-1] means last one, courses[-2] means second from last, ...
courses.append('Art')  #NOTE: append() method is used to add items to list
#print(courses)
courses.insert(1, 'Geography')  #NOTE: insert() method takes two arguments and adds an item to a list at the specified index
#print(courses)
courses_2 = ['HRM', 'Phil']
#courses.insert(4, courses_2)
#print(courses)
#print(courses[4])
# but we wanted to add individual subjects into the list, therefore we use extend() method
courses.extend(courses_2)
#print(courses)
popped = courses.pop()  #NOTE: pop() method is used to remove the last element
#print(popped)
#print(courses)
courses.reverse()  #NOTE: reverse() method is used to reverse the complete list
#print(courses)
courses.sort()  #NOTE: sort() method is used to sort the list elements
#print(courses)
nums = [5, 1, 3, 4, 2]
nums.sort(reverse=True)  #NOTE: to sort in the descending order (by passing arg)
#print(nums)

#NOTE: to not change the original list (say for ex., while sorting), we use sorted(courses)
sorted_courses = sorted(courses)
#print(sorted_courses)

#print(min(nums), max(nums), sum(nums))  #NOTE: min(), max() and sum() functions
#print(courses.index('Physics'))  #NOTE: index() function is used to find the index of a particular element of the list
#print('Biology' in courses)  #NOTE: 'in' to check true or false

for item in courses:  #NOTE: 'item' is just a variable, we can change it to anything; is used for looping list elements 
    print(item)

#NOTE: for printing both the index and the value, we use enumerate() function
    
for index, courses in enumerate(courses):
    print(index, courses)

#NOTE: to start the index value with 1, we pass another arg inside enumerate(), i.e., enumerate(courses, start=1)
    
courses_str = ', '.join(courses)  #NOTE: join - a string method used to convert lists into strings separated by some value
print(courses_str)

new_list = courses_str.split(', ')  #NOTE: split() is used on strings to change them back to list
print(new_list)

#-------------------------------------------------------------------------------------------------------------------

#tuples - difference b/w list and tuple is that these are mutable (can be modified) and immutable (can't be modified) respectively 
tuple_1 = ('Art', 'History', 'Math')  #NOTE: regular brackets unlike lists
tuple_2 = tuple_1
#tuple_1[0] = 'Literature'  #throws error because tuple object does not spport item assignment
print(tuple_1)
print(tuple_2)

#NOTE: tuple has lesser functions than lists because they are immutable (like append(), remove(), etc. are not available)
#NOTE: to modify a tuple, convert it using list() and make changes and, then again convert it into tuple using tuple()
#--------------------------------------------------------------------------------------------------------------------

#sets - unordered and have no duplicates
cs_courses = {'Math', 'History', 'CompSci', 'Physics', 'Math'}
print(cs_courses)  #gives random order every time

#NOTE: membership test - values are checked if they belong to a particular set or not, for ex.,
print('Math' in cs_courses)  #NOTE: can be done with lists and tuples as well, but sets are optimized for this

art_courses = {'Math', 'History', 'Design', 'Art'}
print(cs_courses.intersection(art_courses))  #NOTE: intersection() function checks for common values shared by two different sets
print(cs_courses.difference(art_courses))  #NOTE: difference() function shows values that cs_courses has but art_courses doesn't
print(art_courses.difference(cs_courses))  #vice-versa
print(cs_courses.union(art_courses))  #NOTE: union() function combines two sets

#--------------------------------------------------------------------------------------------------------------------

#IMP_NOTE:

#empty list
empty_list = []      #1
empty_list = list()  #2

#empty tuple
empty_tuple = ()       #1
empty_tuple = tuple()  #2

#empty set
empty_set = {}  #NOTE: this isn't right!! It creates a dict (❌)
empty_set = set()  #use built-in set class(✔️)