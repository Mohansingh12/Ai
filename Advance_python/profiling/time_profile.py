'''there are multiple way we can profile time in python by just using time or fucntion like timeit which run in terminal
or cprofilr which we can use in terminal as well as program'''

import cProfile
import time

def magic(x):
    if x==0:
        return 0
    return x+magic(x-1)
def time_waste(x):
    for i in range(x):
        time.sleep(1)

if __name__ == '__main__':
    prof = cProfile.Profile()
    prof.enable()
    magic(10)
    time_waste(10)
    prof.disable()
    prof.print_stats(sort='cumtime')
