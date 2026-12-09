try:
    # Try to open and read the file
    file = open("File Handling/file.txt", "r")
    content = file.read()
except FileNotFoundError:
    # The file doesn't exist
    print("The file was not found.")
except IOError:
    # Any other input/output error
    print("An I/O error occurred.")
else:
    # Runs only if there was no exception
    print("File content:")
    print(content)
finally:
    # Always runs, whether or not there was an error
    try:
        file.close()
    except NameError:
        print("The file was never opened.")
    except Exception as e:
        print(f"Something went wrong while closing the file: {e}")