# File Read & Write Challenge
def modify_file(input_file, output_file):
    try:
        with open(input_file, "r") as f:
            content = f.read()

        # Example modification: make text uppercase
        modified_content = content.upper()

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"File successfully written to {output_file} 🎉")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
