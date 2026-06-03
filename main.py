# info = ("Teo",1,2,3,4)

# for i in range(len(info)):
#     print(info[i]) 

# for index,value in enumerate(info,start = 0):
#     print(info[index])

# for items in info:
#     print(items)

# user = {
#     "Name": "Nhan Duc",
#     "Tuoi": 17,
#     "Status": "alone"
# }

list_user = ["user001","user002","user003","user004","user005"]

user = {
    list_user[0] : {"name":"Nhan","Tuoi":26},
    list_user[1] :{"name":"Ngan","Tuoi":25},
    list_user[2] :{"name":"Hanh","Tuoi":23},
    list_user[3] :{"name":"tung","Tuoi":22},
    list_user[4] :{"name":"sahur","Tuoi":21},
}
print(user)

for index, value in user.items():
    print(f"Mã: {index}")
    print(f"Tên: {value['name']}")
    print(f"Tuổi: {value['Tuoi']}")