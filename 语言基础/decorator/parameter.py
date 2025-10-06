# def repeat(num):
#     def my_decorator(func):
#         def wrapper(*args, **kwargs):
#             for i in range(num):
#                 print('wrapper {} of decorator'.format(i))
#                 func(*args, **kwargs)
#         return wrapper
#     return my_decorator
#
#
# @repeat(4)
# def greet(message):
#     print(message)
#
# greet('hello world')

import functools


def my_decorator(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print('wrapper of decorator')
        func(*args, **kwargs)

    return wrapper


@my_decorator
def greet(message):
    print(message)


print(greet.__name__)
