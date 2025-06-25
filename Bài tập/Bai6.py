from math import ceil, sqrt, log2

def nhi_phan(p):
    length = int(log2(p)) + 1
    lst = []
    for i in range(length):
        lst.append(p%2)
        p = p//2
    return lst    
def modulos(a,p,mod_n):
    b = 1
    if p == 0:
        return b
    A = a
    lst_k = nhi_phan(p)
    if lst_k[0] == 1:
        b = a
    for i in range(1,len(lst_k)):
        A = A**2 % mod_n
        if lst_k[i] == 1:
            b = A*b % mod_n
    return b 

def invert(a,p):
    u = a
    v = p
    x1, x2 = 1,0
    while u != 1:
        q = int(v/u)
        r = v - q*u
        x = x2 - q*x1
        v = u
        u = r
        x2 = x1
        x1 = x
    return x1%p

def ord(a,n):
    t=1
    while modulos(a,t,n) != 1:
        t+=1
    return t

def discrete_log(p,alpha,belta):
    m = ceil(ord(alpha,p))
    table = {}
    for j in range(m):
        value = modulos(alpha, j, p)
        table[j] = value
    invert_alpha = invert(alpha,p)
    for j in range(m):
        for i in range(m):
            check = belta * modulos(invert_alpha,m*i,p)
            if check == table[j]:
                return m*i+j
    
n = int(input("n: "))
alpha = int(input("alpha: "))
belta = int(input("belta: "))
print(discrete_log(n,alpha,belta))
    
