print(r"  .-----------------. ")
print(r"  | Pythonista   0. |  .-----------. .-----------. .-----------. .-----------.")
print(r"  |-----------------|  |           | |     _     | |     _     | |           |")
print(r"  |  7 |  8 |  9 | +|  |   .---.   | |    / \    | |    (_)    | |   .---.   |")
print(r"  |---|---|---|---| |  |  /  __ \  | |   /   \   | |    | |    | |  /  __ \  |")
print(r"  |  4 |  5 |  6 | -|  |  | /  \/  | |  / /_\ \  | |    | |    | |  | /  \/  |")
print(r"  |---|---|---|---| |  |  | |      | |  |  _  |  | |    | |    | |  | |      |")
print(r"  |  1 |  2 |  3 | x|  |  | \__/\  | |  | | | |  | |    | |___ | |  | \__/\  |")
print(r"  |---|---|---|---| |  |   \____/  | |  \_| |_/  | |    \_____|| |   \____/  |")
print(r"  |  . |  0 |  = | /|  |           | |           | |           | |           |")
print(r"  '-----------------'  '-----------' '-----------' '-----------' '-----------'")
def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return(n1/n2)

operation= {
            "+":add,
            "-":subtract,
            "*":multiply,
            "/":divide
}
def calculator():
    should_accumulate=True
    n1=int(input("what is the first number?:"))
    while should_accumulate:
        for keys in operation:
            print(keys)
        choice=input("pick an operation:")
        n2=int(input("whats the next number"))
        result=operation[choice](n1,n2)
        print(f"{n1} {choice} {n2}={result}")
        choice2=input("type y to continue or n to start again")
        if choice2=="y":
            n1=result
        else:
            should_accumulate=False
            print("\n"*20)
            calculator()
calculator()