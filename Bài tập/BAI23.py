def solve(s):
    n = len(s)
    
    dem = 0
    i = 0
    while i < n:
        if s[i] == '1':
            j =  i + 1
            if j < n and s[j] == '0':
                j += 1
                while j < n and s[j] == '0':
                    j += 1
            if j < n and s[j] == '1':
                dem += 1
                i = j + 1
                continue
        i += 1
    return dem

s = input("Nhập chuỗi ký tự:")
res = solve(s)
print(res)