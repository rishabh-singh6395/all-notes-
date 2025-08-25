
##_____CHAPTER-1______[INTRODUCTION TO PYTHON]
P="RISHABH SINGH"
Y=18
Z = 10+2
print("my name is ;",P)
print("my age is;",Y)
print("my class is ;",Z)



a="home"
b=23
print(type(a))
print(type(b))
print(type(P))
print(type(Y))
print(type(Z))
L="NOTHING"
print(type(L))
M=True
print(type(M)) 



A=10
B=2
C=A/B
D=A//B
print(type(C))
print(type(D))
print(C)
print(D)


V="x"
Q=V*A
print(Q)

o=0.9/0.09
print(o)
print(type(o))

Class=78
print(Class)


print(A%B)
print(A**B)
print(A==B)
print(A!=B)
print(type(A==B))
print(type(A!=B))
print(A>=B)
print (type(A>=B))
print (A<=B)
print(A>B)          #hash  tag krke ham kuch bhi likhe computer ko kuch bhi fark nahi padega code m kuch bhi nahi ayega



#now assingnment operators
num=10
#[num=num+10]=[num += 10] ___both have same meaning
num=num+10
print("num=",num)
num*=10
print("num=",num)
num**=10
print("num=",num)
#[num=num*10]=[num *=10]___also have same meaning

#and ,or oprators
j=55
k=25
print("and oprators=",j==k and j>k)
print("or oprators",j==k or j>k)



#now type conversion
w=float("2")              #agr ham direct 2 ko string form m add krde te float value ke sath to hame ye error bata deta 
                       #isliye hamne string 2 ke sath float likha h jisse python ko samaj aa jaye ye add krvana chahta h 
e=4.25
print(type(w))
print(w+e)

W=3.99994
W=int(W)
print(type(W))
print(W)
print(int(W))

 # INPUT IN PYTHON____________
name=input("entre your name:")
print("welcome:",name)
print ("papa ji namaskaar",name)




##______CHAPTER-2______[STRING AND CONDITIONAL STATEMENTS]


#basic oprations 
#length(len) of string
str1="GLA"
str2="student"
len(str1+"  "+str2)
print(len(str1+"  "+str2))
print (len(str1))
print(len(str2))



#INDEXING_____
str="GLA student"
print(str[9])
print(str[0])
print(str[1])
print(str[5])

#___SLICING____
str="GLA student"
print(str[1:6])
print(str[0:3])
print(str[3:8])
print(str[4:8])
print(str[0:])

str2="apple"
print(str2[-3:-1]) 
print(str2[2:4])




#string function_____


#1 fuction=.endswith()
str5="i am studying python from apna college"
print(str5.endswith("ege"))
print(str5.endswith("app"))


#2nd function=.capitalize()
print(str5.capitalize())

str=str5.capitalize()
print(str)

#3rd function=.replace()
str="my name is rishabh singh rajput and i persuing btech cse in GLA"
print(str.replace("a","o"))
#4th function=.count()
str="my name is rishabh singh rajput and i persuing btech cse in GLA"
print(str.count("a"))




#conditional stament 

marks=int(input("marks of student:"))
if(marks>=90):
    print("grade:A")
if(marks<90 and marks>=80):
    print("grade:B")
if(marks<80 and marks>=70):
    print("grade:C")
elif(marks<70):
    print("grade :D")


#conditional statement




#practice question --> WAP to chek if a number entered by user is odd or even

num=int(input("number is:"))

if(num % 2 == 0):
    print("even")

if(num % 2 !=0):
    print("odd")



    # WAP to find the gretest from 3 number entered by user.
a = int (input("a="))
b=int (input("b="))
c=int(input("c="))

if(a>b and a>c):
    print("first number is largest =",a)
if(b>a and b>c):
    print("second number is largest=",b)
if(c>a and c>b):
    print("third number is larges=",c)




 # practice que 

AGE=int(input("enter your age =" ))
if(AGE>=18):
    print("youare eligible to applying for license")

elif(AGE<18):
    print( "SORRY , but you are not eligible for applying license")



##_______CHAPTER-3________[list and tuples]

tup =[" hello ",2,0,6395078025,]

print(tup)
print(type(tup))

#WAP to ask the users to enter name of their 3 favrite movies & store them in a list

a=input("1st favorite movie=")
b=input("2nd favorite movie=")
c=input("3rd favorite movie=")

list=[a,b,c]

print(list)
print(type(list))


##_____CHAPTER-4_____[DICTIONARY & SET'S]


#dictionary  
student= {
    "name":"rishabh", 
    "subjects":{
        "chem":92,
        "phy":99,
        "maths":95
    }
}
print(student.get("name"))
print(student.get("subjects"))
print(student.items())
print(student.values())
print(student.keys())

student.update({"city":"mathura"})
print(student)

(student.update({"intrest":"gaming"}))
print (student)


##_____CHAPTER-5_____ [LOOPS]

# WHILE LOOPS 

i=1
while i<=100:
    print("h",i)
    i += 1
print(i)


#lets prtactice the que of loops


#Que-1-->print no. from 1 to 100
i = 1
while i<=100 :
    print(i)
    i+=1

#Que-2-->print no.from 100 to 1
i=100
while i>=1:
    print(i)
    i-=1

#Que-3-->print the multiplication table of a no. (n)

n=int(input("table no. is:"))
i=1
while i<=10:
    print(n*i)
    i+=1 
    
#Que-4-->print the element of the following list using a loop  [1,4,9,16,25,36,"rishabh",64,81,100]

nums=[1,4,9,16,25,36,"rishabh",64,81,100]
i=0
while i<=9:
    print(nums[i])
    i+=1



#Que-5-->search for ano. x in this tuple using loop : (1,4,9,16,25,36,49,64,81,100)

nums=(1,4,9,16,25,36,49,64,81,100)
x=int(input("no. is :"))
i=0
while i<=9:
    if(nums[i]== x):
         print("found at idx",i)
    else:
         print("finding....",i)
    i+=1



# BREAK ---example

nums=(1,4,9,16,25,36,49,64,81,100)
x=int(input("no. is :"))
i=0
while i<=9:
    if(nums[i]== x):
         print("found at idx",i)
         break
    else:
         print("finding....")
    i+=1


#continue-----eg-
i=1
while i<=10:
    if(i % 2 ==0):
        i+=1
        continue
    print(i)
    i+=1



#for loop
#eg-
tup=(1,2,3,4,2,8,9)
for val in tup:
    print(val)

#eg-
str="RISHABH SINGH RAJPUT"
for el in str:
    print(el)


    #Que-1 --> print the element of the following list using a loop :[1,4,9,16,25,36,49,64,81,100]

nums=[1,4,9,16,25,36,49,64,81,100]
for val in nums:
    print(val)


    
#Que-2--> search for a no. x in this tuple using loop:[1,4,9,16,25,36,49,64,81,100]

nums=[1,4,9,16,25,36,49,64,81,100]
x=int(input("what no. are you want to find in tuple of variable [nums]:"))

idx=0
for el in nums:
 if(x==el):
  print ("i found it in this tuple of varible [nums]:",x)


  
 #Que-2--> search for a no. x in this tuple using loop:[1,4,9,16,25,36,49,64,49,81,100,49]

nums=[1,4,9,16,25,36,49,64,49,81,100,49]
idx=0
x=49
for el in nums :
    if (el==x):
        print("no. found at idx",idx)
    idx+=1

                     #ye same que h inme diiffrence delkh bas kam ek hi kr rahe h
    
 #Que-2--> search for a no. x in this tuple using loop:[1,4,9,16,25,36,49,64,49,81,100,49]

nums=[1,4,9,16,25,36,49,64,49,81,100,49]
idx=0
x=49
for el in nums :
    if (el==x):
        print("no. found at idx",idx)
        break
    idx+=1
    

#eg- of --> for loop
list=[1,4,7,9.5,474,63543,434,455,4254,255,554,55,523,]
idx=0
for el in list :
    print (el , idx)
    idx+=1



 # RANGE___function...

for x in range(2,9,3):
  print(x)

#que-1-->print no. from 1-100
for x in range(1,101):
  print(x)

#que-2-->print no. from 100-1
for x in range(100,0,-1):
    print(x)

#que-3-->print the multiplication table of a number n
n=int(input("choose the no. for which you want to get table:"))
for x in range(1,11):
    print(n*x)



##____CHAPTER-6____[function and recursion in python]

    #function defination  
def calc_sum(a,b):
    sum=a+b
    print(sum)
    return sum
calc_sum(78,93)
calc_sum(32,79)
calc_sum(5,4)





def print_hello():
    print("hello")


print_hello()
print_hello()
print_hello()
print_hello()
print_hello()
print_hello()


#user defined function
#average of 3 numbers 

def calc_avg(a, b, c):
    sum= a+ b+ c
    avg=sum / 3
    print(avg)
    return avg

calc_avg(1, 2, 3)
calc_avg(3,6,8,) 



# built in function
print("rishabh",end=" ") 
print("singh")



#PRACTICE QUE

#WAF to print the length of list. (list is the parametre)
cities=["vrindavan","mathura","noida","gurgaon"]
def print_list(list):
    print(len(list))

print_list(cities)



#WAF to print the element of list. (list is the parametre)
cities=["vrindavan","mathura","noida","gurgaon"]

def print_list(list):
    for item in list:
        print(item,end=" ")

print_list(cities)


#WAF to find the factorial of n. (n is the parametre) 

def cal_fac(n):

   fac = 1
   for i in range(1, n+1):
      fac *= i
   print( fac )

cal_fac(7)


# WAF to convert USD to INR.
def con(n):
    inr=83*n
    print(n,"USD=",inr,"INR")


con(720)

# home work que
def num(n):
    if n%2==0:
     print("even")
    else:
       print("odd")


num(986)
num(101)
num(43)




def  x(n):
    if (n==1 or n==0):
        return 1
    return x(n-1)*n 

print(x(4))






def show(n):
   if (n==0):
      return
   print(n)
   show(n-1)
   print ("end")

show(6)



#write a recursive function to calculate the sum of first n natural number 
def nat(n):
    if (n==0):
        return 0
    return nat(n-1)+n
    
nat(100)
print(nat(100))



#   ____CHAPTER=8______OOP--> OBJECT ORIENTED PROGRAMING 
class Student():
    name="rishsbh singh rajput"

s1= Student()
print(s1.name)

s2= Student()
print(s2.name)

#more eg-

class Car:
    colour="black"
    brand="mercedecs"

car1=Car()
print(car1.colour)
print(car1.brand)


# more eg-
class Car:
   
    def __init__(self,brand,model):
        self.brand=brand
        self.model=model
        print("my new car is...")


s1 = Car("toyota","corolla")
print(s1.brand,s1.model)

s2=Car("mercedes","benz")
print(s2.brand,s2.model)


#more eg-
class Student:
    college_name="GLA"
    name="anonymous"    #class attr

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
        print("adding new student in database...")


s1=Student("rishabh",85)
print(s1.name)
print(s1.marks)

#more eg-
class Student:
    college_name="GLA"

    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    
    def welcome(self):
        print("welcome student",self.name)

    def get__marks(self):
        return self.marks
    

s1=Student("rishabh",85)
s1.welcome()
print(s1.name)
print(s1.marks)



#creat a student class that takes name & marks of 3 subjects as argument in constructors . then creat a method to print average

class student:
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks


    def get__avg(self):
        sum=0
        for val in self.marks:
            sum += val
        print("hii", self.name,"your avg score is :",sum/3)


        
s1=student("rishabh", [82, 89, 85])
print(s1.name,s1.marks)
s1.get__avg()

s2=student("mahesh",[83,67,89])
print(s2.name,s2.marks)
s2.get__avg()


# create a class with 2 attr. .balance & account no. creat method for debit , credit & printing the balance .


class account:
    def __init__(self,bal,acc):
        self.balance=bal
        self.account=acc


#debit method'
    def debit (self ,amount):
        self.balance -= amount
        print("Rs.",amount ,"was debit")
        print("total balance =", self.balance)

#credit method 
    def credit (self , amount ):
        self.balance += amount
        print ("Rs.",amount,"was credit")
        print("total balance =", self.balance)


acc1= account(10000,12345)
print("private account")
print("Mr. ritik saini your payment history is...")
acc1.debit(1000)
acc1.credit(500)

print("            ")

acc2=account(100000,34446)
print("buisness account")
print("Mr. rishabh singh your payment history is...")
acc2.debit(3456)
acc2.credit(789)
