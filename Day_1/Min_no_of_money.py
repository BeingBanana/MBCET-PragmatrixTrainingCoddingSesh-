b=int(input("Enter the bill amt: "))
p=int(input("Enter the paid amt: "))

n = p-b
print("balance : ",n)

count_100=n//100
n=n%100

count_50=n//50
n=n%50

count_20=n//20
n=n%20

count_10=n//10
n=n%10

count_5=n//5
n=n%5

count_2=n//2
n=n%2

count_1=n

print("number of notes: ",count_100+count_50+count_20+count_10+count_5+count_2+count_1)


