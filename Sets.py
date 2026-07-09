s1={1,2,3,4,"dawood"}
s2={7,8,4,9,6}


print(s1.union(s2))   #union
print(s1.update(s2))  #update method

s3={6,8,9,6,8}
for values in s3: #using for loop
    print(values)
names={"ali","dawood","ahmed","muneeb"}
names2={"azan","zoan","rohan"}
print(names.intersection_update(names2))   #intersection update method
print(names.intersection(names2))     #intersection

cities={"gojra","toba tak singh","faislabad","multan"}
cities2={"lahore","gujrat","gojra","kharachi"}
print(cities.isdisjoint(cities2))    #disjoint method
print(cities.symmetric_difference(cities2))   #symmetric difference
print(cities.symmetric_difference_update(cities2))

countries={"pakistan","malysia","europe","america"}
countries2={"pakistan"}
print(countries.difference(countries2))        #difference method
print(countries.difference_update(countries2))

s4={1,2,3,4,"dawood"}
s5={3,4}

print(s4.issuperset(s5))      #issuperset
print(s4.issubset(s5))        #issubset
(s4.add(9))       #add method
print(s4)
items=(s4.pop())      #pop method
print(s4)
print(items)

(s4.clear())    #clear all set mothod
print(s4)

games={"cricket","football","hockey"}
games2={"bedminton","volleyball","tabletennis"}

print(games.copy())         #copy method
print(games.remove("cricket"))    #remove method

if "cricket" in games:  #using if else for checking any value
    print("yes")
else:
    print("no")






