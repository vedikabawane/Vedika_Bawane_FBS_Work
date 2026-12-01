import pickle
class Student:
    def __init__(self,rNo,name,marks):
        self.rollNo=rNo
        self.name=name
        self.marks=marks

    def setName(self,newName):
        self.name=newName
    def getName(self):
        return self.name
    
    def __str__(self):
        return f"{self.rollNo}{self.name}{self.marks}"
s1=Student(63,'Vedika',90)
s2=Student(18,"Smriti",89)
# # with open("abcde.txt",'w')as f:
#     f.write(str(s1))
# with open("abcde.txt",'r')as f:
#     d=f.read()
#     print(d)
#     # d.setName("Vedu")
#     dlist=d.split()
#     print(dlist)
#     id=int(dlist[0])
#     name=dlist[1]
#     marks=dlist[2]
#     e1=Student(id,name,marks)
#     e1.setName("Ram")
#     print(e1)


with open("abc.dat",'wb+')as f:
    pickle.dump(s1,f)
    pickle.dump(s2,f)
    f.seek(0)
    d1=pickle.load(f)
    d2=pickle.load(f)
    print(d1)
    print(d2)