try:
    # الف
    outfile = open("grades.txt", "w")
    outfile.writelines(["Ali:18\n", "Zahra:19\n", "Amir:15\n", "Sara:17\n"])
    outfile.close()

    # ب
    infile = open("grades.txt", "r")
    lines = infile.readlines()
    infile.close()

    for line in lines:
        lst = line.split(":")
        print(lst[0])

# ج
except FileNotFoundError:
    print("Error: File not found.")
except OSError:
    print("Error: Could not open or read the file.")