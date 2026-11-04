def main():
    some_data = 5
    other_data = 10

    output_file = open("output.txt", "w")
    output_file.write(str(some_data) + "\n")
    output_file.write(str(other_data) + "\n")
    output_file.close()

    output_file.close()

    # ---------------------------------------------------

    all_data_in_file = []

    input_data = open("output.txt", "r")
    for line in input_data:
        print(line.strip())
        all_data_in_file.append(line.strip())
    print(int(all_data_in_file[0] + int(all_data_in_file[1])))


if __name__ == "__main__":
    main()

# Writing data to file
# Reading data from file