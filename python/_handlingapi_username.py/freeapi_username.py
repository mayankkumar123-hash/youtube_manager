import requests

def fetch_random_user_freeapi():
    url = "https://api.freeapi.app/api/v1/public/randomusers/user/random"
    response = requests.get(url) #sends an https GET request to the url
    data = response.json() #responsds in json format
    #response.json() -> converts this json into a python libraray

    if data["success"] and "data" in data:
        # data["success"] -> "success" = True
        user_data = data["data"]
        username = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username, country
    else:
        raise Exception("Failed to fetch user data")
    
def main():
    try:
        username, country = fetch_random_user_freeapi()
        print(f"Username: {username} \nCountry: {country}")
    except Exception as e:
        print(str(e))

if __name__ == "__main__": 
    main()



# explanation
# __name__ is a special variable that Python creates automatically.

# Its value depends on how the file is used.

# There are only two possibilities.

# Case 1: You run the file directly

# Suppose your file is named app.py.

# You run it like this:

# python app.py

# Python automatically sets

# __name__ = "__main__"

# So the condition becomes

# if "__main__" == "__main__":

# which is

# True

# Therefore,

# main()

# runs.

# Case 2: Another file imports it

# Suppose you have another file.

# app.py

# def main():
#     print("Hello")

# test.py

# import app

# Now Python sets

# __name__ = "app"

# because the filename is app.py.

# So the condition becomes

# if "app" == "__main__":

# which is

# False

# So

# main()

# does not run.

# Why is this useful?

# Imagine your file contains many functions.

# def add():
#     pass

# def delete():
#     pass

# def update():
#     pass

# def main():
#     print("Program Started")

# If another program imports this file, you usually want to use the functions—not automatically start the program.

# That's exactly what this check prevents.

# Think of it like a TV remote 📺

# Imagine main() is the Power button.

# if __name__ == "__main__":

# is asking:

# "Did the user press the Power button directly?"

# ✅ Yes → Turn the TV on (main() runs).
# ❌ No → Don't turn it on automatically.
# Another example
# def greet():
#     print("Hello!")

# print("File Loaded")

# if __name__ == "__main__":
#     greet()
# Running the file directly
# python demo.py

# Output:

# File Loaded
# Hello!
# Importing it
# import demo

# Output:

# File Loaded

# Notice that greet() does not run, because the if condition is false.

# Easy way to remember
# if __name__ == "__main__":

# means:

# "If this file is being run directly, execute the code below."

# Otherwise, if the file is only being imported into another Python program, skip that code.

# This is why many Python programs put their starting code inside a main() function and call it only through this check. It keeps the file reusable: you can run it as a program or import it as a module without triggering its main logic automatically.
 