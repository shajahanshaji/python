def safe_divide():
    try:
        numerator = int(input("Enter The Numerator(a whole number):"))
        denaminator = int(input("Enter The denaminator(a whole number):"))
        result = numerator/denaminator
    except ValueError:
        print("\n Error : Invalid input ! Pleaseensure Both Inputs are whole Numbers")
        result = None
    except ZeroDivisionError:
        print("\n Error:cannot divide by zero !")
        result = None
    except Exception as e:
        print(f"\n An unexpected error occured : {e}")
        return result
    finally:
        print("--End of Division Attempt--")
        return result
division_result = safe_divide()
if division_result is not None:
    print(f"The result is : {division_result}")