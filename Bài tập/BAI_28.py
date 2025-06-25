def is_vowel(char):
    return char in ['a', 'e', 'i', 'o', 'u']

def solve(s):
    n = len(s)
    bad = False

    def bt(index, v, c):
        nonlocal bad
        if bad:
            return
        if v > 5 or c > 3:
            bad = True
            return
        if index == n:
            return
        #đệ quy
        char = s[index]
        if char == '?':
            bt(index + 1, v + 1, 0)
            bt(index + 1, 0, c + 1)
        elif is_vowel(char):
            bt(index + 1, v + 1, 0)
        else:
            bt(index + 1, 0, c + 1)

    bt(0, 0, 0)
    if bad:
        return "BAD"
    else:
        return "GOOD"

if __name__ == "__main__":
    s = input("Nhập chuỗi cần kiểm tra: ")
    print(solve(s))
