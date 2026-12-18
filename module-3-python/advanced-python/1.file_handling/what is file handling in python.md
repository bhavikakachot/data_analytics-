# what is file handling in python ?

1. file handling is used to refers to the process of reading file or writing on the file there we used file handling

2. it allows you to interact with files on your computer , enabling you to stored retrieved data persistently 

3. file handling s used to read | write | data to files , which can be useful for tasks such as logging data storage and configuration managements

4. file handling is used to read | write on text files , binary files , csv , excels files data via file handling

5. file handling provides some inbuilt function used to handel files that can be easy to work with files to write | generate or create or open files in file handling

# function used in file handling in python 

- **open():** open a file return file object

- **read():** read the content of file

- **write():** write data to the file

- **close():** close a  open file

-**with** this is an statements where we used for open file and read | write on file but not need to closed file its automatically close files content of data 

- **seek():** move the file pointer to a specific position in the file

- **tell():** return the current position of the pointer

- **flush():**flushes the internal buffer that can be all data write on a file

- **os.remove():**delete a file from file systems

- **os.rename():**rename a file from file systems

- **os.path.direname():**return a directory name of a file


# file handling used some file mode to read | write | append 

**r :** read mode is used to open file for read content if file does not exist can't create a new file

**r+ :**read | write mode is used to open file for read content if file does not exist can't create a new file

**w :**:write mode is used to open file for write on  content if file does not exist create new  create a new file

**w+ :**write | read mode is used to open file for write | read  content if file does not exist can't create a new file

**a :**append mode is used to open file and append some data on content if file does exist create a new file  

**a+ :**append and read mode is used to open file and append and read  some data on content if file does exist create a new file 