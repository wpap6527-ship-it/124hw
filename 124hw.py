class string :
    def __init__(self , a):
        self.a =a

    def  rev(self):

         print(self.a[::-1])
        
word =input("enter any word")

a= string(word)
a.rev()