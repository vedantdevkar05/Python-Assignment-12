def DisplayFactors(no):
    for i in range(1, no + 1):
        if(no % i == 0):
            print(i, end=" ")
    print()

def main():
    value = int(input("Enter number : "))

    DisplayFactors(value)

if __name__ == "__main__":
    main()
