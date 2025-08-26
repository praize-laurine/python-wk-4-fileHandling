def file_read_write():

    # Asking the user to input filename

    filename = input("Enter the filename to read: ")

    try:
        # Trying to read the file

        with open(filename, "r") as file:
            content = file.read()
        
        # Modifying the file content : convert to uppercase

        modified_content = content.upper()

        # Writing modified content to a new file

        new_filename = "modified_" + filename
        with open(new_filename, "w") as new_file:
            new_file.write(modified_content)

        print(f"File processed successfully! Modified file saved as: {new_filename}")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename and try again.")
   
    
# Running the program
file_read_write()
