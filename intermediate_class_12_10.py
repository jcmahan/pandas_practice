# one may pass a function as a parameter

def greet():
    print('Hello Everyone')

def execute(func):
    func()

execute(greet)

# nested functions: 

def outer():
    def inner():
        print("this is the inner function")
    inner()
outer()

# need to create one decorator that can be used with multiple functions
def loading_data():
    print('job started')
    print('Loading Data')
    print('job completed')

def transforming_data():
    print('job started')
    print('Transforming Data')
    print('job completed')

# basic syntax of a decorator:
def my_decorator(func):
    def wrapper():
        print('\nthis is from the wrapper') 
        func()
    return wrapper

def load_table():
    print('Loading data')

load_table = my_decorator(load_table)
load_table()

# easier way to call a decorator:
@my_decorator
def load_table1():
    print('\nloading table')

load_table1()

@my_decorator
def load_table2():
    print('transforming data')

load_table2()

from datetime import datetime

# print(datetime.now())

def etl_logs(func):
    def wrapper(*args, **kwargs):
        print('load starting')
        print('start time:', datetime.now())
        func(*args, **kwargs)
        print('load done')
        print('end time:', datetime.now())
    return wrapper

@etl_logs
def transform_table(tablename, schema, database_name):
    print(f"loading data into {database_name}.{schema}.{tablename}")

transform_table('sales','dbo','mydb')

def handle_failure(func):
    def wrapper(*args, **kwargs):
        try:
            func(*args, **kwargs)
        except Exception as error:
            print('job failed')
            print('error:', error)
    return wrapper

@handle_failure
def calculate():
    print(10/0)

calculate()