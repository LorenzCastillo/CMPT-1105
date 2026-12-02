# Print all the elements of a list on different liens using recursion
# NO loops at all

def print_all_elements_in_list(list_to_print, n):
    if n == len(list_to_print):
       return
    else:
        print(list_to_print[n])
        print_all_elements_in_list(list_to_print, n+1)


def print_all_elements_in_list_solution(list_to_print):
    if len(list_to_print) == 1:
        print(list_to_print[0])
    else:
        print(list_to_print[0])
        print_all_elements_in_list_solution(list_to_print[1:])


def main():
    n = 0
    example_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


    print_all_elements_in_list(example_list, n)
    print_all_elements_in_list_solution(example_list)


if __name__ == "__main__":
    main()