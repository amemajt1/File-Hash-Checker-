#Second project to improve my python and cybersecurity skills - File Hash Tool 
#Hashing - is a method that takes any type of data (word, file, full message, etc.) and converts it into a short, fixed-length of letters and numbers.
#this result is called - HASH CODE
#File hash tool takes a file and generates a unique hash code - "fingerprint" for that file. I will focus on MD5 and SHA256 


#1 - import the lbraries 

#Hashlib library - used to create hashes of data. 
import hashlib 

from os import name
from tkinter import * 



def main():

    #window to present the hash file checker 

    window = Tk()
    window.title("File Hash Tool")
    window.geometry("1000x500")

    #Hash file function 
    def hash_file(file_name):

        #3 - read file in binary mode 
        #Hash functions operate on bytes - I opened the file in binary mode to ensure I was hashing the exact contents of the file 
        #without any text encoding or line-ending conversions.

        name = file_name.get()

        with open(name, "rb") as file:
            data = file.read()

        #4 - compute MD5 + SHA256 hash

        md5_hash = hashlib.md5(data).hexdigest()
        sha256_hash = hashlib.sha256(data).hexdigest()

        label_result_md5.config(text = md5_hash)
        label_result_sha256.config(text = sha256_hash)


    #Label Title 
    label_title = Label(window, text = "File Hash Tool", font=("Arial", 24))
    label_title.pack()

    #Label instructions 
    label_instructions = Label(window, text = "Enter the name of the file you want to hash:" , font=("Arial", 16))
    label_instructions.pack()

    #Entry window to enter the name of the file 
    #2 - ask user for the file

    file_name = Entry(window, font = ("Arial", 16))
    file_name.pack()

    #button to trigger the hash calculation
    button = Button(window, text = "hash file", command = lambda: hash_file(file_name))
    button.pack()
    
    #Label to displa the results 

    label_result_md5 = Label(window, text = "", font =("Arial", 12))
    label_result_md5.pack()

    label_result_sha256 = Label(window, text = "", font = ("Arial",12))
    label_result_sha256.pack()

    window.mainloop()


#5 - display results through Tkinter GUI 

main()
