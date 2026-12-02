from inputimeout import inputimeout, TimeoutOccurred

def rating_system():
    invalid_message = ("Invalid input. Please chose between 1 and 5, where is 1 very bad, and 5 very good\n")

    print("\nHow would you rate the ordering process?\n")
    print("1: Very bad")
    print("2: Bad")
    print("3: Average")
    print("4: Great")
    print("5: Amazing!\n")

    failed_attempts = 0
    try:
        while failed_attempts < 3:
            rating = inputimeout(prompt="Enter your rating: ", timeout=10)
            if rating in ("1", "2", "3", "4", "5"):
                print("Thank you for your sharing your opinion!")
                break
            else:
                failed_attempts = failed_attempts + 1
                if failed_attempts == 3:
                    print("We appreciate your perseverance, but too many wrong attempts were done")
                    rating = ""
                else:
                    print(invalid_message)
    except TimeoutOccurred:
        rating = ""
    return rating