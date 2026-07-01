def count_words_in_file(filename):
    try:
        # Open the text file in read mode
        with open(filename, 'r', encoding='utf-8') as file:
            content = file.read()
            
            # Split the content into words using whitespace
            words = content.split()
            
            # Count the total number of words in the list
            word_count = len(words)
            
            print(f"\nSuccessfully read '{filename}':")
            print(f"Total Number of Words: {word_count}")
            
    except FileNotFoundError:
        print(f"\nError: The file '{filename}' was not found.")
        print("Please make sure the file exists and you typed the name correctly.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

def main():
    print("--- Basic Word Counter ---")
    print("Description: Counts the number of words in a text file.\n")
    
    # Prompt the user to input the filename/path
    user_file = input("Enter the text file name (e.g., sample.txt): ")
    
    # Run the word counter function
    count_words_in_file(user_file)

if __name__ == "__main__":
    main()
  
