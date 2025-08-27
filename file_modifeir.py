# File Modifier with Error Handling

def modify_content(content):
    """
    Modify the content of the file.
    Example modification: convert all text to uppercase.
    """
    return content.upper()

def main():
    # Step 1: Ask user for the input filename
    input_filename = input("Enter the filename to read: ")

    # Step 2: Ask user for the output filename
    output_filename = input("Enter the filename to save modified content: ")

    try:
        # Step 3: Read from the input file
        with open(input_filename, "r") as infile:
            content = infile.read()

        # Step 4: Modify the content
        modified_content = modify_content(content)

        # Step 5: Write modified content to the output file
        with open(output_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"File processed successfully! Check '{output_filename}'.")

    # Error handling
    except FileNotFoundError:
        print(f"Error: The file '{input_filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read/write the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
