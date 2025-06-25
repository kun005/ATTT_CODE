def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0
    else:
        gcd, x1, y1 = extended_gcd(b, a % b)
        x = y1
        y = x1 - (a // b) * y1
        return gcd, x, y

def Invert_Fp(a, p):
    gcd, x, _ = extended_gcd(a % p, p)
    if gcd != 1:
        raise ValueError("Không tồn tại nghịch đảo")
    return x % p

def ecc_add(P, Q, a, p):
    if P is None:
        return Q
    if Q is None:
        return P

    x1, y1 = P
    x2, y2 = Q

    if x1 == x2 and (y1 + y2) % p == 0:
        return None 

    if P != Q:
        tu = (y2 - y1) % p
        mau = (x2 - x1) % p
    else:
        tu = (3 * x1**2 + a) % p
        mau = (2 * y1) % p

    y = tu * Invert_Fp(mau, p) % p
    x3 = (y**2 - x1 - x2) % p
    y3 = (y * (x1 - x3) - y1) % p

    return (x3, y3)

def ecc(P, n, a, p):
    R = None
    Q = P
    while n > 0:
        if n % 2 == 1:
            R = ecc_add(R, Q, a, p) # R = R + Q
        Q = ecc_add(Q, Q, a, p) #Nhân đôi Q
        n //= 2
    return R

if __name__ == "__main__":
    p = int(input())
    a = int(input())
    b = int(input()) 
    x, y = map(int, input().split())
    nA = int(input())

    G = (x, y)
    PA = ecc(G, nA, a, p)
    if PA is None:
        print("0 0") 
    else:
        print(f"{PA[0]} {PA[1]}")
