
def nto(n):
    if n < 2:
         return 0
    for i in range (2, int(n**0.5) + 1):
         if n % i == 0:
             return 0
         return 1

def modular_ex(a, b, m):
    if m == 1:
       return 0
    res = 1
    a = a % m
    while b > 0:
        if b % 2 == 1:
            res = (res * a) % m
        a = (a * a) % m
        b = b // 2 
    return res  
    
p = int(input("Nhap so nguyen to p: "))
g = int(input("Nhap phan tu nguyen thuy g: "))
x = int(input("Nhap khoa rieng x: "))

if not nto(p) or x < 1 or x > p -2:
    print("Du lieu khong hop le")
    exit()

y = modular_ex(g, x, p)
print("Khoa cong khai y la:", y)


  