name = input("file name: ")
word = input("word: ")

tlines = 0
mlines = 0

try:
    with open(name, "r") as file:
        print("matching lines:")
        for line in file:
            tlines += 1
            if word.lower() in line.lower():
                print(line.strip())
                mlines += 1

    print("total lines:", tlines)
    print("matching lines:", mlines)

except FileNotFoundError:
    print("file not found")
