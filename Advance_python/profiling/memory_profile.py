''' in memory profile we can profile the memory by using tracemalloc by starting and snapsorting or we can use external libraries like line profiler'''
from line_profiler import profile

@profile
def cal(x):
    for i in range(x):
        for j in range(x):
            a=x*x

cal(10)