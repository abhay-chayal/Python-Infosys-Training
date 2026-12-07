print("--Understanding the local and global variable concept ")

x=9

print("before : ",x)
def fn(x):
    x+=2
    return x
print(fn(x))

print("after : ",x)

print(x)
print()

#  global problem 
print()
print("---global problem---  : ")
count=0
def add():
    global count
    count+=1
add()
add()                   # count bdhega because global variable is being accessed and altered
print( count)


#  global problem 
print()
print("---global problem---  : ")