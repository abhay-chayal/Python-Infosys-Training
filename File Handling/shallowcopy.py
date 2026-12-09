import copy
original = [[1,2,3],[4,5,6]]
shallow = copy.copy(original)
deep=copy.deepcopy(original)





print(original)
original[0][0]=100
print('shallow : ',shallow)
print('deep : ',deep)


