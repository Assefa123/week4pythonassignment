def file_read_write():
    filename = input("Enter the filename to read: ")

    try:
        f = open(filename, "r")
        content = f.read()
        f.close()

    
        modified = content.upper()

        new_name = "modified_" + filename
        nf = open(new_name, "w")
        nf.write(modified)
        nf.close()

        print("Modified file saved as", new_name)

    except FileNotFoundError:
        print("File not found. Try again.")
    except PermissionError:
        print("You don't have permission to open this file.")


file_read_write()
