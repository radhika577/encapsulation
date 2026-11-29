# class should be public
# class Person:
#     def __init__(self,name,salary):
#         #data is private 
#         self.__name=name
#         self.__salary=salary
#     # methods are public to communicate
#     def getName(self):
#         return self.__name
#     def getSalary(self):
#         return self.__salary
#     def setName(self,change_name):
#         self.__name=change_name
#     def setSalary(self,change_salary):
#             self.__salary=change_salary

# p=Person("Hero",95000)
# print("Before Updating")
# print("Name : ",p.getName())
# print("Salary : ",p.getSalary())

# p.setName("Zero")
# p.setSalary(98000)
# print("After Updating")
# print("Name : ",p.getName())
# print("Salary : ",p.getSalary())




# class Student:
#     def __init__(self,name,student_id,course,fee):
#         self.__name=name
#         self.__student_id=student_id
#         self.__course=course
#         self.__fee=fee
#     def getName(self):
#         return self.__name
#     def getStudent_id(self):
#         return self.__student_id
#     def getCourse(self):
#         return self.__course
#     def getFee(self):
#         return self.__fee
#     def setName(self,change_name):
#         self.__name=change_name
#     def setStudent_id(self,change_id):
#         self.__student_id=change_id
#     def setCourse(self,change_course):
#         self.__course=change_course
#     def setFee(self,change_fee):
#         self.__fee=change_fee

# s=Student("Radhika",101,"Python",40000)
# print("-------------Before Updating------------")
# print("Name of Student : ",s.getName())
# print("Student ID : ",s.getStudent_id())
# print("Course : ",s.getCourse())
# print("Fee : ",s.getFee())
# s.setName("Janu")
# s.setStudent_id(102)
# s.setCourse("Java")
# s.setFee(45000)
# print("-------------After Updating-------------")
# print("Name of Student : ",s.getName())
# print("Student ID : ",s.getStudent_id())
# print("Course : ",s.getCourse())
# print("Fee : ",s.getFee())



# class Bank:
#     def __init__(self,accNo,blc):
#         self.__accNo=accNo
#         self.__blc=blc
#     def getAccNo(self):
#         return self.__accNo
#     def getBlc(self):
#         return self.__blc
#     def setAccNo(self,accNo):
#         self.__accNo=accNo
#     def deposit(self,blc):
#         self.__blc=self.__blc+blc
#     def withdraw(self,withdraw):
#         if (self.__blc>withdraw):
#             self.__blc=self.__blc-withdraw
#             return self.__blc
#         else:
#             return "Insufficient Balance"
    

# sbi=Bank(1004,9000)
# print("Before Updating")
# print("Account Number :",sbi.getAccNo())
# print("Bank Balance : ",sbi.getBlc())
# sbi.setAccNo(1005)
# sbi.deposit(5000)
# sbi.withdraw(2000)
# print("After Updating")
# print("Account Number :",sbi.getAccNo())
# print("Bank Balance : ",sbi.getBlc())

#Mobile Example      
# class Mobile:
#     def __init__(self,brand,price):
#         self.__brand=brand
#         self.__price=price

#     def getBrand(self):
#         return self.__brand

#     def getPrice(self):
#         return self.__price

#     def setBrand(self,brand):
#         self.__brand=brand

#     def setPrice(self,price):
#         self.__price=price

#     def discount(self,amount):
#         self.__price=self.__price-amount


# m=Mobile("Samsung",30000)

# print("Before Updating")
# print("Mobile Brand :",m.getBrand())
# print("Mobile Price :",m.getPrice())

# m.setBrand("OnePlus")
# m.setPrice(35000)
# m.discount(5000)

# print("After Updating")
# print("Mobile Brand :",m.getBrand())
# print("Mobile Price :",m.getPrice())


#Hospital Example
# class Hospital:
#     def __init__(self,patient_name,age,disease):
#         self.__patient_name=patient_name
#         self.__age=age
#         self.__disease=disease
#     def getPatientName(self):
#         return self.__patient_name
#     def getage(self):
#         return self.__age
#     def getdisease(self):
#         return self.__disease
#     def setPat_Name(self,name):
#         self.__patient_name=name
#     def setpat_age(self,age):
#         self.__age=age
#     def setpat_disease(self,disease):
#         self.__disease=disease

# p=Hospital("Laxmi",55,"High BP")
# print("--------------Before Updating------------")
# print("Patient Name : ",p.getPatientName())
# print("Age : ",p.getage())
# print("Disease : ",p.getdisease())
# p.setPat_Name("Venkateshwarlu")
# p.setpat_age(62)
# p.setpat_disease("Diabetes")
# print("--------------After Updating------------")
# print("Patient Name : ",p.getPatientName())
# print("Age : ",p.getage())
# print("Disease : ",p.getdisease())


