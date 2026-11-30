# f=open("abc.txt",'r')
# # d=f.read()     #data string chya format madhe read karte
# # d=f.readline()  #string chya format mdhe read karte line by line
# d=f.readlines()   #string chya format mdhe read karte line by line
# print(d)
# print(type(d))
# f.close()
# print(f.readlines())   


# f=open("ABCD.txt",'w')     #automatically file crate hoti hai
# f.write("I am good in EVS")


# f=open("ABCD.txt",'a')     
# f.write("\nI am good in EVS")


# with open("abc.txt",'r')as f:
#     d=f.read()
#     print(d)

# try:
#     with open("abhc.txt",'r')as f:
#         d=f.read()
#         print(d)
# except Exception as e:
#     print(e)
# print("I am good in coding")


# with open("abc.txt",'r+')as f:
#     f.write("MI")
#     d=f.read()
#     f.write("KKR")
#     print(d)

# with open("abc.txt",'w+')as f:
#     f.write("RCB Won the 2 Cups")
#     print(f.tell())
#     f.seek(0)
#     d=f.read()
#     print(d)


with open("abc.txt",'a+')as f:
    print(f.tell())
    f.seek(19)
    d=f.readlines()
    print(d)
    print(f.tell())
