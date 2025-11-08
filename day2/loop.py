# print(1)
# print(2)
# print(3)
# print(4)
# print(5)

# for i in range(1, 6):
#     print(i)

# i = 1; 

# while i < 6:
#     print(i)
#     i+=1;
    
# sum = 0;    
# for i in range(1,101):
#     sum += i

# print(sum)

# i = 1;
# sum = 0
# while True:
#     if(i > 100) :
#         break
#     sum +=i
#     i+=1
    
# print(sum)

# num = int(input("Enter you number: ")) 
# fact = 1;
# while True:
#     if(num == 0):
#         break
#     fact*=num
#     num-=1;
    
# print(fact)

# for i in range(1,101) :
#     if i % 2 == 0 :
#         print(i, "is Even Number")

start = int(input("Enter your start number"))
end = int(input("Enter your end number"))

for i in range(start,end+1) :
    if i % 2 == 1 :
        print(i, "is Odd Number")

