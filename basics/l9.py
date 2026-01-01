import my_module   #to import a module in the same directory
#import my_module as mm   #NOTE: to use a different name for the module we use 'as'
import random   #NOTE: to choose anything random
import math   #NOTE: for mathematical functions
import datetime   #NOTE: for date and time
import calendar   #NOTE: for calendar
import os   #NOTE: for access to underlying os
import sys   #NOTE: to access system path list

courses = ['Math', 'Art', 'Physics', 'CompSci']
index = my_module.find_index(courses, 'Math')
print(index)

'''NOTE: to use find_index() function directly from the module, we write 'from my_module import find_index'.
In this case, index = find_index(courses, 'Math') 
But this method gives access only to find_index() function and not everything in the module, for ex.,
we cannot access the 'test' variable in here. To access 'test', 'from my_module import find_index, test'.
'''

#NOTE: to access everything, 'from my_module import *' ---> but not recommended(because it makes it harder to track down problems in code)

'''Where does py import these modules from (basically where does it check for these modules)?
ANS> system path 

print(sys.path)

NOTE: The first entry in the module search path is the directory that contains the input script, if there is one.
Otherwise, the first entry is the current directory, which is the case when executing the interactive shell, a -c command, or -m module.
'''

random_course = random.choice(courses)
print(random_course)

rads = math.radians(90)   #conversion from degree to radian
print(rads)
print(math.sin(rads))   #for sine of the radian value

today = datetime.date.today()
print(today)

print(calendar.isleap(2017))   #NOTE: isleap() function checks if a year is leap or not

print(os.getcwd())   #NOTE: getcwd() ---> current working directory

#NOTE: __(double underscore) means dunder and they invoke special files, for ex.,
print(os.__file__)   #shows the location of the os module(file)