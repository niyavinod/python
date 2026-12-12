#Create a dictionary
# my_dict={"name":"john","age":30,"city":"New York"}
# another_dict=dict(name="Alice",age=25,city="Los angles")
# print(my_dict)
# print(another_dict)

#Empty_dict
# Empty_dict={}
# print(Empty_dict)

#Accessing dict
#"brackets
# my_dict={"name":"John","age":30}
# print(my_dict["name"])

#Using get
# print(my_dict.get("age"))
# print(my_dict.get("salary"))

#changing dict
# my_dict={"name":"John","age":30}
# my_dict["age"]=31
# print(my_dict) 

# 
# my_dict["city"] = "New York"
# print(my_dict)

#Adding Items to a Dictionary
# my_dict = {"name": "John", "age": 30}
# my_dict["city"] = "New York"
# print(my_dict) 

#Removing Items from a Dictionary
#pop(key)
# my_dict = {"name": "John", "age": 30, "city": "New York"}
# age = my_dict.pop("age")
# print(age) 
# print(my_dict) 

#popitem
# my_dict = {"name": "John", "age": 30}
# last_item = my_dict.popitem()
# print(last_item)

#del
# my_dict = {"name": "John", "age": 30}
# del my_dict["age"]
# print(my_dict) 

#Copying a Dictionary
#Using copy
# original = {"name": "John", "age": 30}
# copy_dict = original.copy()
# print(copy_dict)

#Nested Dict
#nested_dict = {
#  "person1": {"name": "John", "age": 30},
#  "person2": {"name": "Alice", "age": 25}
# }
# print(nested_dict["person1"]["name"])

#Dict methods
#key
# my_dict = {"name": "John", "age": 30}
# print(my_dict.keys()) 

#Update
# my_dict = {"name": "John", "age": 30}
# my_dict.update({"city": "New York", "age": 31})
# print(my_dict) 

#Fromkeys
# keys = ["name", "age", "city"]
# new_dict = dict.fromkeys(keys, "Unknown")
# print(new_dict) 

#setdefault
# my_dict = {"name": "John", "age": 30}
# city = my_dict.setdefault("city", "New York")
# print(city) # Output: New York
# print(my_dict)

#frozendict
# a=frozendict({"name":"john","age":25})
# print(a)

# a["name"]="jake"
# print(a) 

