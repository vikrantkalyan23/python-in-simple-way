"""
Range
List
String
Set
Tuple
Dictionary

"""

# # Loop through range()
# for i in range(1,11):
#     print(i)
 
# # Loop through list   
# list1 =[2,3,4,5,6]
# for l in list1:
#     print(l)

# # Loop through string
# name = "Vikrant"
# for c in name:
#     print(c)

# # Loop through Set
# set1 = {1,2,3,4,5}
# for i in set1:
#     print(i)

# # Loop through Tuple
# tuple1 = (2,3,3,4,6,3,5)
# for i in tuple1:
#     print(i)
    
# Loop through Dictionary
dict1 = {
    "name": "Vikrant",
    "city": "Chandigarh",
    "country":"India"
}
for key,value in dict1.items():
    print(f"{key} => {value}")
