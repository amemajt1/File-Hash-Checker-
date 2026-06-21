#Second project to improve my python and cybersecurity skills - File Hash Tool 
#Hashing - is a method that takes any type of data (word, file, full message, etc.) and converts it into a short, fixed-length of letters and numbers.
#this result is called - HASH CODE
#File hash tool takes a file and generates a unique hash code - "fingerprint" for that file. I will focus on MD5 and SHA256 


#1 - import the lbraries 

#Hashlib library - used to create hashes of data. 
import hashlib 

from tkinter import * 
from tkinter import filedialog

def main():

    #window to present the hash file checker 

    window = Tk()
    window.title("File Hash Tool")
    window.geometry("1000x500")
    icon = PhotoImage(file = "file_icon.png")
    window.iconphoto(True, icon)


    #Variable so the both function can access the file
    selected_file = ""

    #Open file function - nonlocal lets a function modify a variable that belongs to an outer function 
    def open_file():
        nonlocal selected_file
        selected_file = filedialog.askopenfilename()
        
        label_selected_file.config(text = "Selected file: " + selected_file)


    #Hash file function 
    def hash_file():

        #3 - read file in binary mode 
        #Hash functions operate on bytes - I opened the file in binary mode to ensure I was hashing the exact contents of the file 
        #without any text encoding or line-ending conversions.

        name = selected_file

        with open(name, "rb") as file:
            data = file.read()

        #4 - compute MD5 + SHA256 hash

        md5_hash = hashlib.md5(data).hexdigest()
        sha256_hash = hashlib.sha256(data).hexdigest()

        label_result_md5.config(text ="MD5: " + md5_hash)
        label_result_sha256.config(text = "SHA256: " + sha256_hash)


    #Label Title 
    label_title = Label(window, text = "File Hash Tool", font=("Arial", 24))
    label_title.place(x = 500, y=140, anchor = "center")
    
    #Making an icon smaller
    icon = icon.subsample(10,10)
    #Icon Label
    icon_label = Label(window, image = icon)
    icon_label.place(x = 650, y=140, anchor = "center" )

    #Label instructions 
    label_instructions = Label(window, text = "Select the file you want to hash:" , font=("Arial", 16))
    label_instructions.place(x = 500, y=200, anchor = "center")
    

    #button to select file using file dialog 
    button_select = Button(window, text = "Select File", command = lambda : open_file())
    button_select.place(x = 500, y=250, anchor = "center")

    #Label to display selected file 
    label_selected_file = Label(window, text="", font=("Arial", 12))
    label_selected_file.place(x = 500, y=280, anchor = "center")

    #button to trigger the hash calculation
    button_hash = Button(window, text = "hash file", command = lambda: hash_file())
    button_hash.place(x = 500, y=320, anchor = "center")

    #5 - display results through Tkinter GUI 
    #Label to display the results 

    label_result_md5 = Label(window, text = "", font =("Arial", 12))
    label_result_md5.place(x = 500, y=350, anchor = "center")

    label_result_sha256 = Label(window, text = "", font = ("Arial",12))
    label_result_sha256.place(x = 500, y=380, anchor = "center")

    window.mainloop()




main()
