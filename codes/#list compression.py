#list compression

num=[1,2,3,4]

num_power_2=[n**2 for n in num]
print (num_power_2)

#with loop
num_power_2=[]
for n in num:
    num_power_2.append(n**2)


#map
num_power_2=list(map(lambda n : n**2, num))
