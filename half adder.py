def half_adder(a,b):
    s = a^b
    carry = a&b
    return s, carry

print("A\tB\t|\tCARRY\tSUM")
for a in [0,1]:
    for b in [0,1]:
        s,carry= half_adder(a,b)
        print(a, b, "|", carry, s, sep="\t")