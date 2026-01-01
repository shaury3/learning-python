#functions
def hello_func():   #NOTE: def = definition
    #pass (if we want to leave the function empty for now)
    print("Hello Function!")
    '''NOTE: if we return "Hello Function!" instead of print, then calling the function won't do anything
    and we would have to write print(hello_func())'''

hello_func()  #function calling

def greeting_func(greeting, name = 'You'):   #NOTE: here 'You' is the default specified value, which is printed when no parameter is passed
    return '{}, {}'.format(greeting, name)

print(greeting_func('Hi', 'Corey'))

#--------------------------------------------------------------------------------------------------------------------
#NOTE: Required positional arguments have to come before keyword arguments in python!!!

#def example_function(arg1, arg2, kwarg1=None, kwarg2=None):
    # function implementation

# Correct usage
#example_function(1, 2, kwarg1='a', kwarg2='b')

# Incorrect usage (will result in a syntax error)
#example_function(arg1=1, arg2=2, 'a', 'b')
#--------------------------------------------------------------------------------------------------------------------

def student_info(*args, **kwargs):
    print(args)
    print(kwargs)

#NOTE: args(for non-keyword arguments) ---> tuple and kwargs(for keyword arguments) ---> dict
    
courses = ['Math', 'Art']
info = {'name': 'John', 'age': 21}
student_info(*courses, **info)   #NOTE: '*' for passing every item individually as arg and '**' for passing every item individually as kwarg