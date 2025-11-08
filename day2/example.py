# # sum = 0; 

# # for i in range(1,101):
# #     if i%7==0 and i%2==0:
# #         print(i)
# #         sum+=i

# # print(sum)

# # sum = 0; 

# # i = 1;
# # while True:
# #     if sum >= 500:
# #         break
# #     sum+=1;
# #     print(i)
# #     i+=1;

# # print(sum)

# name = "Rafe Uddaraj"


# length = 0;

# for i in name:
#     print(i)
#     length +=1;

# print(len(name))

amount = int(input("Enter your amount : "))

if(amount <=100):
    print("আমি কিছু নিতে পারব না।")
elif amount >= 500 and amount < 1000:
    print("আমি প্যান্ট নিতে পারব।")
elif amount >= 1000 and amount < 1500:
    print("আমি প্যান্ট ও সেই সাথে শার্ট ও নিতে পারব।")
else:
    print("ইচ্ছা মতো নিতে পারব।")