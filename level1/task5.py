def reverse_string(s):
    r=""
    for i in range(len(s)-1,-1,-1):
        r=r+s[i]
    

    if r == s:
        print("The String is a Palindrome")
    else:
        print("The string is not a Palindrome")    


str=input("Enter the String:")
reverse_string(str)

