student = {
"name":"shruti",
"age": 20
}
print(student["name"])

dict1={'name':'sumago infotech','address':['nashik','pune']}
print(dict1)
print(dict1['name'])
print(dict1['address'])
print(dict1['address'][0])
print(len(dict1))
data={1:'shruti',2:{'a':'python','b':'css'}}  #nested dictnory
print(data[2])
print(data[2]['a'])
data['price']=200 # add new key value
print(data)
dict1['address']='nashik' # update value
print(dict1)
print(dict1.get('name'))
print(dict1.keys())
print(dict1.values())
print(dict1.items())
dict1.update(data)
print(dict1)
dict1.popitem() # remove last
print(dict1)
dict1.pop(2) # remove specific
print(dict1)
d=dict1.copy()
print(d)
d.clear()
print(d)
