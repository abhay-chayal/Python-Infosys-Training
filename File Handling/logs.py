from datetime import datetime

f= open("File Handling/file.txt","a+")
#print(f.read())
timest= datetime.now()

cont=f"She : How are you ..   changes made on {timest}"
f.write(cont)
f.close()


