"""in python even we have automatic garbage collection still ther are instance of memory leaks in -
Global lists or dictionaries growing indefinitely.
- Unbounded caches.
- Circular references involving finalizers.
- Event listeners or callbacks that are never released.
- Keeping unnecessary references to large datasets."""

import tracemalloc

tracemalloc.start()
arr=[]
def caches_ubound(data):
    arr.append(data)

for i in range(10000):
    caches_ubound('data')
current, peak = tracemalloc.get_traced_memory()

print("Current:", current)
print("Peak:", peak)

tracemalloc.stop()