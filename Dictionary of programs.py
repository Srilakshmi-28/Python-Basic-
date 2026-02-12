#dictionary of programs
d = {"name":"Ram","age":25,}

#accessing values
print(d["name"])

#add new key-value pair
d["city"] = "Delhi"

#update value
d["age"] = 30
print(d)

#Delete key
del d["city"]
print(d)

#check if key exists
if "name" in d:
    print("name exists in dictionary")

#Get list of keys
print(d.keys())

#Loop through dictionary
for key in d:
    print(key, ":", d[key])

#count frequency of characteristics in a string using dictionary
string= "Hello"
freq = {}
for char in string:
    freq[char] = freq.get(char,0)+1
for key,value in freq.items():
    print(key,":",value)

#Program to Swap Keys and Values
d = {
    "a": 1,
    "b": 2,
    "c": 3
}

swapped = {}

for key, value in d.items():
    swapped[value] = key

print("Original Dictionary:", d)
print("Swapped Dictionary:", swapped)
 
 #merge two dictionaries
d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4}

d1.update(d2)

print("Merged Dictionary:", d1)