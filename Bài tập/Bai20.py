
def modular(a, b, m):
    if m == 1:
        return 0
    res = 1
    a = a % m 
    while b > 0:
        if b % 2 == 1:
            res = (res * a) % m 
        a = (a * a) % m #bình phương cơ số
        b //= 2 #dịch sang phải
    return res
def Tach(n):
    S = 0
    while n % 2 == 0:
        S += 1
        n //= 2
    return S, n

def miller_rabin(n, r, a, j_max):
    s, r = Tach(n - 1)
    y = modular(a, r, n)
    if y != 1 and y != (n - 1):
        j = 1
        if j_max > s - 1:
            print("Too many steps")
        while j <= j_max and y != (n - 1):
            y = modular(y, 2, n)
            if y == 1:
                return y
            j += 1
        if j <= j_max:
            return y
        if y != (n - 1):
            return y
    return y 

def main():
    n = int(input("Enter n: "))
    r = int(input("Enter r: "))
    a = int(input("Enter a: "))
    j_max = int(input("Enter j_max: "))

    res = miller_rabin(n, r, a, j_max)
    print(res)
if __name__ == "__main__":
    main()