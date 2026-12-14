def remove(s):
    n=int(input())
    a=""
    for i in range(len(s)):
        if i==n:
            continue
        else:
            a+=s[i]
    return a
print(remove("sample"))