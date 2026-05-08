# import secrets
# import string

# alphabet=string.ascii_letters+string.digits
# while True:
#     password=''.join(secrets.choice(alphabet)for i in range(10))
#     if(any(c.islower()for c in password)and any(c.isupper()
#     for i in password)and sum(c.isdigit()for c in password)&gt;=3):
#         print(password)
#         break


# import time
# n = int(input("Saniyəni daxil edin: "))
# while n >= 0:
#     print(n)
#     time.sleep(1)  
#     n -= 1

# print("Bitdi!")


# data = [
#     {"device": "iphone", "price": 3000, "count": None}, 
#     {"device": "samsung", "price": 2500, "count": 3},
#     {"device": "xiaomi", "price": 2100, "count": None},
#     {"device": "nokia", "price": 1800, "count": 4}
# ]

# total = sum(item["price"] * item["count"] for item in data if item["count"] is not None)

# print(total)




# import os
# import shutil

# os.mkdir("dersler")

# with open("dersler/ders1.txt", "w") as f:
#     f.write("Bu ders1 faylidir")

# with open("dersler/ders2.txt", "w") as f:
#     f.write("Bu ders2 faylidir")

# os.remove("dersler/ders1.txt")

# os.rename("dersler/ders2.txt", "dersler/Python Notlar.txt")

# os.makedirs("Python/General Python")

# shutil.move("dersler/Python Notlar.txt", "Python/General Python/Python Notlar.txt")

# desktop_path = os.path.join(os.path.expanduser("~"), "Desktop", "Python Notlar.txt")
# shutil.copy("Python/General Python/Python Notlar.txt", desktop_path)

# os.rmdir("dersler")

# print("Butun emeliyyatlar ugurla icra olundu!")



