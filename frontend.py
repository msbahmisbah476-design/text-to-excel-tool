from tkinter import *
from tkinter import filedialog
import backend

def select_file():
    file_path = filedialog.askopenfilename()

    if file_path:
        result = backend.convert_file(file_path)
        result_label.config(text=result)

def create_ui():

    root = Tk()
    root.title("Smart File Converter")
    root.geometry("450x300")

    Label(root, text="Smart File Converter", font=("Arial", 16)).pack(pady=10)

    Button(root, text="Choose File", command=select_file).pack(pady=10)

    global result_label
    result_label = Label(root, text="", wraplength=400)
    result_label.pack(pady=20)

    root.mainloop()