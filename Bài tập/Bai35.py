def solve():
    s = input().strip()
    n = int(input())
    words = [input().strip() for _ in range(n)]
    
    L = len(s)
    #Tạo mảng đánh dấu vị trí cần in đậm
    bool = [False] * L
    for word in words:
        wlen = len(word)
        start = s.find(word)
        # tìm tất cả vị trí xuất hiện, kể cả chồng lấp
        while start != -1:
            for i in range(start, start + wlen):
                bool[i] = True
            start = s.find(word, start + 1)
    res = []
    i = 0
    while i < L:
        if bool[i]:
            # bắt đầu một vùng in đậm
            res.append("<b>")
            # chạy đến khi hết vị trí bold liên tiếp
            while i < L and bool[i]:
                res.append(s[i])
                i += 1
            res.append("</b>")
        else:
            # ký tự bình thường
            res.append(s[i])
            i += 1
    
    print("".join(res))


if __name__ == "__main__":
    solve()
