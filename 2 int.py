def main():
    try:
        use_in=input("Enter an Integer: ").strip()
        number=int(use_in)
        if number > 0:
            print(f"{number} is Positive.")
        elif number < 0:
            print(f"{number} is Negative.")
        else :
            print(f"The Number is Zero.") 
        if number % 2 == 0:
            print(f"{number} is Even.")
        else :
            print(f"{number} is odd.") 
    except ValueError:
        print("Invalid Input! Please Enter a Valid Integer.")
        main()
if __name__=="__main__":
    main()