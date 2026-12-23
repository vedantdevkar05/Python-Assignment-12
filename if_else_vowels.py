def ChkVowel(ch):
    if(ch in ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U')):
        print("Vowel")
    else:
        print("Consonant")

def main():
    char = input("Enter character : ")

    ChkVowel(char)

if __name__ == "__main__":
    main()
