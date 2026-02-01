#Task: String Reversal
def reverse_string(s):
    r=""
    for i in range(len(s)-1,-1,-1):
        r=r+s[i]
    return r


str=input("Enter the String:")
rev = reverse_string(str)
print("Reverse string is:",rev)
