def main():
    some_example = "hello world"
    print(some_example)

    print("The first character of the string", some_example[0])
    # Returns an error
    # some_example[0] = "H"

    goal_result = "Hello World"
    some_result = goal_result
    print(some_result)

    num_words = 1
    for character in some_example:
        if character == " ":
            num_words += 1
    print("This string has", num_words, "words")


    # ---------------------------------------------------------------------------

    some_other_data = "hElLo worlD"

    print(some_example.upper())

    if some_example.upper() == some_other_data.upper():
        print("They are the same")
    else:
        print("They are not the same")

    some_number = input("Enter a number: ")

    while not some_number.isdigit():
        some_number = input("Enter a number WITH digits: ")
    print("The result is", int(some_number) + int(some_number))


if __name__ == "__main__":
    main()

# Strings as immutable sequences
# Building up goal string
# Some common string methods