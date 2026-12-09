
def pro(*args):
    res=1
    for i in args:
        res*=i
    return res


print(pro(2,3))

print(pro(2,3,4))

