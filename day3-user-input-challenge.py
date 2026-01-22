name=input("what is you name:")
print("nice you meet you",name)

math=int(input("what is your maths subject marks:"))
science=int(input("what is your marks in science :"))
english=int(input("what is your marks in english :"))

total= math+science+english
percentage=(math+science+english*100)/4

print("Total",total)
print("Percentage",percentage)

if percentage>=90:
    print("TOPPER!")

elif percentage>=75:
    print("EXCELLENT!") 

elif percentage>=50:
     print(" PASS")

else:
    print(name ,"Needs Improvement") 

          