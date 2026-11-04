# AVOID THIS (Global Variable)
# num_lines_to_print = 5

def print_times_table(lines_to_print):
    sum_of_stuff_in_table = 0

    for i in range(1, lines_to_print):
        print(i, " ", i**i)
        sum_of_stuff_in_table += i + (i**i)

    return sum_of_stuff_in_table

def main():
    num_lines_to_print = 5
    answer = print_times_table(num_lines_to_print)
    print("The answer here is", answer)
    print_times_table(num_lines_to_print + 2)
    print("The 2nd answer is", answer)
    print_times_table(num_lines_to_print - 2)
    print("The 3rd answer is", answer)

if __name__ == '__main__':
    main()

# Review Examples
# Functional Design of programs
# Local vs Global variables
# Parameters passed into functions with main holding data
# Default values