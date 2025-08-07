import requests

BASE = "http://127.0.0.1:5000/"


data = [{"name": "how to clean", "views":150, "likes": 26},
        {"name": "street ball session", "views":2000, "likes": 500},
        {"name": "how to apply pressure", "views":478854, "likes": 10}
]

def clear_all():
    for i in range(len(data)):
        requests.delete(BASE + f"video/{str(i)}")

clear_all()

for i in range(len(data)):
    response  = requests.post(BASE + f"video/{str(i)}", data[i])
    print(response.json())


# input()
# response = requests.delete(BASE + "video/0")
# print(response)

response = requests.patch(BASE + "video/2", {"likes":558})
print(response.json())



    