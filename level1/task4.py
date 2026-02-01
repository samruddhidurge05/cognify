#Task: Calculator Program

def cal():
    while True:
        user = input("Type 'yes' to exit or press Enter to continue: ").strip().lower()
        if user == "yes":
            print("EXIT FROM CALCULATOR")
            break

        n1 = int(input("ENTER THE FIRST NUMBER:")) 
        n2 = int(input("ENTER THE SECOND NUMBER:"))
        op = input("+,-,*,/,%): ").strip()

        if op == "+":
            print("ADDITION:", n1 + n2)
        elif op == "-":
            print("SUBTRACTION:", n1 - n2)
        elif op == "*":
            print("MULTIPLICATION:", n1 * n2)
        elif op == "/":
            print("DIVISION:", n1 / n2)
        else:
            print("Invalid operation!")

cal()