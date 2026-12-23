def DisplayNumbers(no):
    for i in range(1, no + 1):
        print(i, end=" ")
    print()

def main():
    value = int(input("Enter number : "))

    DisplayNumbers(value)

if __name__ == "__main__":
    main()
