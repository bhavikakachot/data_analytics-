with open("list.txt","a+") as file:
    if file.mode == "a+":
        file.write("\nthis is a new line")

        file.seek(0)
        content=file.read()
        print(content)