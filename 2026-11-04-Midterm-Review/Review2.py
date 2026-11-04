def lists_are_weird_arguments(some_list, some_value):
    some_list.append(some_value)
    some_value *= 2

def main():
    prime_numbers_less_than_five = (1, 2, 3)
    print(prime_numbers_less_than_five)
    print(prime_numbers_less_than_five[0])

    user_ages = [18, 25, 40]
    user_ages.append(25)

    if 19 in user_ages:
        user_ages.remove(19)
    print(user_ages)

    # -------------------------------------------------------------

    for age in user_ages:
        print(age)

    guess_of_oldest = user_ages[0]
    index_of_oldest = 0

    for i in range(len(user_ages)):
        if user_ages[i] > guess_of_oldest:
            guess_of_oldest = user_ages[i]
            index_of_oldest = i

    print("The oldest person is ", guess_of_oldest, "found at index ", index_of_oldest)

    # -------------------------------------------------------------

    some_data = [1, 2, 3, 4, 5]
    some_other_data = 5
    lists_are_weird_arguments(some_data, some_other_data)
    print("In main, some_data is", some_data, "other_data is", some_other_data)




if __name__ == "__main__":
    main()

# List as mutable sequence vs tuple
# List iteration approaches
# How list funcitons would pass to functions