# def function_name(parameters):
#     function body

# define a simple function:
def greet():
    print('Hello! Welcome.')

greet()

# def a function with a parameter
def greeting(name):
    print(f'Hello {name}!')

greeting('James')
greeting('Alex')

#simple data engineering example
def load_table(tablename):
    print(f'Loading {tablename}')

load_table('sales')
load_table('customers')

tables = ['sales', 'customers', 'products']
for table in tables:
    load_table(f'{table}\n')

#returning a value -- print displays information, return gives a result back for further processing
def square(number):
    return number**2

result = square(5)
print(f'The square is {result}')

def add(a,b):
    return(a+b)
result2 = add(10, 20)
print(result2)

# what to do when you don't know how many arguments a fumction will get?
# this is set up to only take 2 arguments, it'll fail if you pass in more/less:
def show_value(a, b):
    print(a,b)
show_value('sales', 'customer')

def show_values(*args):
    print(*args)
    print(args)
    print(type(args))

show_values('sales', 'customers', 'products')

def load_tables(*args):
    for table in args:
        print('Loading:', table)
load_tables('sales', 'customers')
load_tables('sales', 'customers', 'products', 'results')

# keyword args: lets a function receive multiple keyword arguments
def show_values(**kwargs):
    print(kwargs)

show_values(table='sales', schema='dbt', database = 'MyDB')

def show_values2(**kwargs):
    print(kwargs['table'])
    print(kwargs['schema'])
    print(kwargs['database'])

show_values2(table='sales', schema='dbt', database = 'MyDB')

def show_values3(*args):
    for i in range(len(args)):
        print(i, args[i])
show_values3('sales', 'customers', 'MyDB', 'dbt')