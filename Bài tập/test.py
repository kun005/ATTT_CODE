def Invert_Fp(a, p):
    u = a
    v = p
    x1, x2 = 1, 0
    while u != 1:
        q = v // u
        r = v - q * u
        x = x2 - q * x1
        v = u
        u = r
        x2 = x1
        x1 = x
    if x1 < 0:
        return x1 + p
    return x1 % p

def ecc_key(p, a, x1, y1, n):
    def add_point(x1, y1, x2, y2):
        if x1 == x2 and y1 == y2:
            denom = 2 * y1 % p
            if denom == 0:
                return None
            return (3 * x1**2 + a) * Invert_Fp(denom, p) % p
        else:
            denom = (x2 - x1) % p
            if denom == 0:
                return None
            return (y2 - y1) * Invert_Fp(denom, p) % p

    x2, y2 = x1, y1
    for _ in range(n - 1):
        slope = add_point(x1, y1, x2, y2)
        if slope is None:
            return "Lỗi: Không thể tính điểm do mẫu = 0"
        x3 = (slope**2 - x1 - x2) % p
        y3 = (slope * (x1 - x3) - y1) % p
        x2, y2 = x3, y3

    return x2, y2

if __name__ == "__main__":
    p = int(input("Enter p: "))
    a = int(input("Enter a: "))
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    n = int(input("Enter n: "))

    result = ecc_key(p, a, x, y, n)
    print("Result:", result)
