# def demo2():
#     print("I am in demo2")
# def main():
#     print(f"Name={__name__}")

# def greet():
#     print("Wellcome to FBS")
# def main():
#     print(f"Name={__name__}")
#     demo2()
#     greet()
# main()

import demo1
def demo2():
    print("I am in demo2")
def main():
    print(f"Name={__name__}")

def greet():
    print("Wellcome to FBS")
if __name__=="__main__":
    demo2()
    greet()
    demo1.demo1()
