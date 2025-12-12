Lab Work #6: File Operations and Exception Handling

Task Description
Develop a class for working with XML files that includes basic operations for reading, writing, and appending data, along with an exception handling system and operation logging.
Main objectives:

Task 1: Create a file handling class with file existence validation
Task 2: Implement methods for reading, writing, and appending to XML files
Task 3: Develop custom exceptions (FileNotFound, FileCorrupted)
Task 4: Create a parameterized decorator for operation logging
Task 5: Implement logging to console and file

Features
File handling class:

Check file existence during initialization
Read XML file contents
Write data to file (overwriting existing content)
Append data to file (preserving previous content)

Custom exceptions:

FileNotFoundError - raised when file is not found
FileCorruptedError - raised when file is corrupted or access issues occur

Logging decorator:

Parameter mode="console" - logs to console
Parameter mode="file" - logs to text file
Automatic exception handling and logging in decorated methods

Project Structure

lab6.py - class for file operations and logged decorator
README.md - lab work description

How to Run

Make sure you have Python 3 installed.
Clone or download the repository.
Run the lab6.py file through the command line.
