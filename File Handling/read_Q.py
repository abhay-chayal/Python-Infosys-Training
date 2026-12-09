f= open("File Handling/PASSPORTPHOTO.jpg","rb")

print(type(f.read()))
f.seek(0)
print(f.read()[:10])
