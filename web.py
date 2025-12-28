file=open("data.txt","w")
file.write("My name is Keerthi")
file.close()

file=open("data.txt","r")
data=file.read()
file.close()

data=data.replace("Keerthi","Karthika")
file=open("data.txt","w")
file.write(data)
file.close()

import os
os.remove("data.txt")