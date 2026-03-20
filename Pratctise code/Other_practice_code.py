# a=[1,3,2,3,4,11,5,3,1,2,5,3,4,2,1]
# print(a)
# print(type(a))
# a=set(a)
# print(a)
# print(type(a))

# a=set()
# a.add(1)
# a.add(3)
# a.add(4)
# a.add(2)
# a.add(0)
# a.add("Bhavya")
# a.add('a')
# print(a)


# a=(3,4,6,2,7)
# print(type(a))
# print(a)
# a=list(a)
# a.remove(4)
# print(type(a))
# print(a)
# a=tuple(a)
# print(type(a))
# print(a)
# a={1,2,3,4,5}
# print(type(a))
# print(a)
# # a=list(a)
# # a.pop(2)
# a.pop()
# print(type(a))
# print(a)
# a.pop()
# print(type(a))
# print(a)
# a.pop()
# print(type(a))
# print(a)
# a.pop()
# print(type(a))
# print(a)
# a.pop()
# print(type(a))
# print(a)
# a={1,2,3,4,5}
# print(a)
# print(len(a))
# a.add(6)
# print(a)
# a.remove(4)
# print(a)
# print(a.pop())
# print(a)
# a={2,6,4,0,8,6,3,1,45,67,23,94,90}
# a=set(a)
# print(a)
# a.clear()
# print(a)
# print(a.intersection({1,4,9}))

#*********************************************A dictionary with english to hind word meanings*****************************************************************
# a={
    # "school":"Vidyalay",
    # "language":"bhasha",
    # "women":"Nari",
    # "india":"Bharat"
# }
# print(a.get(input("Enter the english word you want to find the meaning:\n"

#********************************************Playing a mp3 file using playsound module*******************************************************************
# from playsound import playsound
# playsound("C:\\Users\\DELL\\Downloads\\Navy.mp3")

#********************************************The difference between an integer and a string****************************************************************
# a=set()
# a.add(20)
# a.add(20.0)
# a.add("20")
# print(a)

#******************************************Entering 8 numbers in an empty set******************************************************************************
# a=set()
# for i in range(8):
#     a.add(int(input("Enter a number: ")))
# print(a)

#******************************************An Empty set or An Empty Dictionary*********************************************************************************
# s1={}
# s2=set()
# print(type(s1))
# print(type(s2))

#*********************************************Collecting datd of friends and fav languages in a dictionary*******************************************************
# a={}
# for x in range(3):
#     b=input("Enter your name: ")
#     c=input("Enter your prefrence language: ")
#     a.update({b:c})
# print(a.items())

#*********************************************Testing the if-elif-else ladder************************************************************************************
# a=6
# if a%2==0:
#     print("It is a multiple of 2")
# elif a%3==0:
#     print("It is a multiple of 3")
# elif a%6==0:
#     print("It is a multiple of 6")
# else:
#     print("nither 2 nor 3")    

#***********************************************Elegiblity test to vote************************************************************************************
# age=int(input("Enter your age: "))
# if age==18 or age>18:
#     print("You are elegible to caste a vote!")

# else:
#     print("Sorry! you are not elegible to caste a vote, try next year!")


# ****************************************Getting the largest out of the three*****************************************************************************
# a=int(input("Enter a number: "))
# b=int(input("Enter a number: "))
# c=int(input("Enter a number: "))
# if a>b and a>c:
#     if b>c:
#         print(a,">",b,">",c)
#     else:
#         print(a,">",c,">",b)
# if b>a and b>c:
#     if a>c:
#         print(b,">",a,">",c)
#     else:
#         print(b,">",c,">",a)
# if c>a and c>b:
#     if a>b:
#         print(c,">",a,">",b)
#     else:
#         print(c,">",b,">",a)


# ****************************************Getting the largest out of the three (Shorter)********************************************************************
# a=[int(input("Enter a number: ")),int(input("Enter a number: ")),int(input("Enter a number: "))]
# a.sort()
# print(a[0],"<",a[1],"<",a[2])

# #******************************************Making a music player**************************************************************************************
# quiting=False
# while quiting==False:
#     options=("Press (1) for Dua Lipa - Cool","Press (2) for Genie Rap","Press (3) for Navy","Press (4) for Old Town Road","Press (5) for Tak Dhina Dhin","Press (6) for Zaroori Tha","Or press (Q) to Quit")
#     print("\nYour Options are: ")
#     print(options[0])
#     print(options[1])
#     print(options[2])
#     print(options[3])
#     print(options[4])
#     print(options[5])
#     print(options[6])
#     a=input("Enter your Choice: ")
#     from playsound import playsound
#     if a=='1':
#         playsound("C:\\Users\\DELL\\Downloads\\Dua Lipa - Cool.mp3")
#     elif a=='2':
#         playsound("C:\\Users\\DELL\\Downloads\\Genie Rap.mp3")
#     elif a=='3':
#         playsound("C:\\Users\\DELL\\Downloads\\Navy.mp3")
#     elif a=='4':
#         playsound("C:\\Users\\DELL\\Downloads\\Old Town Road.mp3")
#     elif a=='5':
#         playsound("C:\\Users\\DELL\\Downloads\\Tak Dhina Dhin.mp3")
#     elif a=='6':
#         playsound("C:\\Users\\DELL\\Downloads\\Zaroori Tha.mp3")
#     elif a=='Q':
#         quiting==True
#     else:
#         print("Invalid requist!!!")


##*****************************************************Practise set of chapter 6 in python*************************************************************
# #Q1
# the_4_numbers_entered_by_the_user=[input("Enter a number: "),input("Enter a number: "),input("Enter a number: "),input("Enter a number: ")]
# the_4_numbers_entered_by_the_user.sort()
# print(the_4_numbers_entered_by_the_user[3]," is the greatest number of all!!!")


# #Q2
# total_maximum_marks=int(input("Enter total maximum marks in each exam: "))
# hindi_marks=int(input("Enter your Hindi marks: "))
# english_marks=int(input("Enter your English marks: "))
# math_marks=int(input("Enter your Math marks: "))
# if ((hindi_marks+english_marks+math_marks)/(total_maximum_marks*3)>=0.4) and (hindi_marks/total_maximum_marks>=0.33) and (english_marks/total_maximum_marks>=0.33) and (math_marks/total_maximum_marks>=0.33):
#     print("You are pass!!!")
# else:
#     print("You are fail!!!")


# #Q3
# comment=input("Enter yor comment: ")
# if comment.find("make a lot of money")>=0 or comment.find("buy now")>=0 or comment.find("subscribe now")>=0 or comment.find("click this")>=0 :
    # print("This is a spam contante")


# #Q4
# username=input("Enter your username: ")
# if len(username)<10:
#     print("Your username has less than 10 characters!!!")
# elif len(username)==10:
#     print("Your username has 10 characters!!!")
# else:
#     print("Your username has less than 10 characters!!!")

# # Q5
# name_list=["Rahul","Suman","Raj","Bhavya","Yash"]
# name_find=input("Enter your name: ")
# def find_word(a,b):
#     '''This function will find a string in a list'''
#     try:
#         if a.index(b)>=0:
#             x=True
#     except Exception as r:
#         x=False
#     finally:
#         return x
# if find_word(name_list,name_find)==True:
#     print("Your name is one the list!!!")
# else:
#     print("Sorry, your name is not on the list!!!")

#*****************************************IN is god dam important**************************************
#*****************************************File operations**********************************************
# patho="C:\\Users\\DELL\\Downloads\\this.txt"
# myfile=open(patho,"r")
# # cont = myfile.read(16)
# # print(cont)
# # myfile.close()
# # patho="C:\\Users\\DELL\\Downloads\\this.txt"
# # myfile=open(patho,"r")
# # for i in range(10):
# #     cont = myfile.read(i)
# #     print(cont)
# mylist=list(myfile.readlines())
# print(mylist[0])
# myfile.close()
# pathu="C:\\Users\\DELL\\Downloads\\this3.txt"
# new_file=open(pathu,"w")
# print(new_file.write("Bhavya Sharma\nIs a cool guy\nI like him (; "))
# new_file.close()
# new_file=open(pathu,"r")
# print(new_file.read())
# new_file.close()


# #******************************************Writing an HTML file using python***********************************
# path_of_the_file="C:\\Users\\DELL\\Downloads\\bhavya.html"
# mode_to_open="w"
# title_matrial="The_Cpp_program_created_using_python"
# body_matrial="cool"
# material_to_write='''<!DOCTYPE html>
# <html lang="en">
# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=2.0">
#     <title>'''+title_matrial+'''</title>
# </head>
# <body>'''+body_matrial+'''</body>
# </html>'''
# opened_file=open(path_of_the_file,mode_to_open)
# opened_file.write(material_to_write)
# opened_file.close()
# mode_to_open="r"
# opened_file=open(path_of_the_file,mode_to_open)
# print(opened_file.read())
# opened_file.close()



# #******************************************Writing a C++ file using python***********************************
# 
# path_of_the_file="C:\\Users\\DELL\\Desktop\\The_Cpp_program_created_using_python.cpp"
# mode_to_open="w"
# material_to_write='''#include<iostream>
# using namespace std;
# int main()
# {
    # cout<<"Hello World\\n";
    # return 0;
# }'''
# opened_file=open(path_of_the_file,mode_to_open)
# opened_file.write(material_to_write)
# opened_file.close()
# mode_to_open="r"
# opened_file=open(path_of_the_file,mode_to_open)
# opened_file.read()
# opened_file.close()
