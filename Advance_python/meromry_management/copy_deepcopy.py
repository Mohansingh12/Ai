"""in nested list and dictonory in simple copy only the outer part of the list is copied and the inner list remain the same refrence
but in deep copy the outer and inner list has both copied seprately"""
import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(100)

print(shallow)
print(deep)