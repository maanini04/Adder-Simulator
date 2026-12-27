def full_adder(a,b,c):
    s= (a&(1-b)&(1-c)) | ((1-a)&(1-b)&c) | (a&b&c) | ((1-a)&(1-c)&b)
    carry= (a&c) | ((1-a)&b&c) | (a&b&(1-c))
    return s,carry
print("A\tB\tC\t|\tCARRY\tSUM")
for a in [0,1]:
    for b in [0,1]:
        for c in [0,1]:
            s,carry=full_adder(a,b,c)
            print(a, b, c, "|", carry, s, sep = "\t")
