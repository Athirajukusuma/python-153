num=int(input("Enter a number: "))
# Step1:find length
length=len(str(num))
# Step 2: separate digits and calculate sum
temp=num
sum_val=0
while temp>0:
    digit=temp % 10
    sum_val+=digit**length
    temp//=10
# Step 3: check condition
if sum_val==num:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
