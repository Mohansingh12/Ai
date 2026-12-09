""" garbage collector is a tool in python that optimize the memory during the execution of program"""
import gc

def fun(x):
    if x==0:
        return 1
    return x+fun(x-1)
print(fun(5))
print(gc.isenabled())
gc.enable()
gc.collect()