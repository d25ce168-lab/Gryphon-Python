try:
    file = open("customer.txt", "r")

    data = file.read()

    print("Customer Details:")
    print(data)

except FileNotFoundError:
    print("Error: File not found!")

except Exception as e:
    print("Error:", e)

finally:
    try:
        file.close()
        print("File closed successfully")
    except NameError:
        print("File was not opened")

    print("Program completed")