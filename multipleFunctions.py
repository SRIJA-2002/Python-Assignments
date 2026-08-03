class SubfieldsInAI():
    def Subfields():
         print("Sub-fields in AI are:")
         subfields=["Machine Learning","Neural Networks","Vision","Robotics","Speech Processing","Natural Language Processing"]
         for i in subfields:
           print(i)

SubfieldsInAI.Subfields()

class OddEven():
    def OddEven():
      num=int(input("Enter a number:"))
      if num %2==0:
        print(f"{num} is Even number")
      else:
        print(f"{num} is odd number")

OddEven.OddEven()
      
class EligibilityForMarriage():
     def Eligible():
        Gender=input("Enter your Gender:")
        Age=int(input("Enter your Age:"))
        if Gender=="Male" and Age>=21:
           print("ELIGIBLE")
        elif Gender=="Female" and Age>=18:
           print("ELIGIBLE")
        else:
           print("NOT ELIGIBLE")

EligibilityForMarriage.Eligible()           

class FindPercent():
    def percentage():
     sub1=int(input("Subject1:"))
     sub2=int(input("Subject2:"))
     sub3=int(input("Subject3:"))
     sub4=int(input("Subject4:"))
     sub5=int(input("Subject5:"))
    
     total=sub1+sub2+sub3+sub4+sub5
     percent=(total/500)*100

     print("Total:",total)
     print("Percentage:",percent)

FindPercent.percentage()        

class triangle():
    def triangle():
      Height=int(input("enter the Height:"))
      Breadth=int(input("enter the Breadth:"))

      Area=(Height*Breadth)/2
      print("Area formula:(Height*Breadth)/2")
      print("Area of Triangle:",Area)

      h1=int(input("enter the Height1:"))
      h2=int(input("enter the Height2:"))
      b=int(input("enter the Breadth:")) 

      perimeter=h1+h2+b
      print("Perimeter formula:Height1+Height2+Breadth")
      print("perimeter of Triangle:",perimeter)

triangle.triangle()