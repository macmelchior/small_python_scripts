import tkinter as tk
from tkinter import ttk

KG_TO_LBS = 2.20462

class KgToLbsConverter:
    def __init__(self, root):
        root.title("Kg to Lbs converter")
        root.geometry("=400x400")
        # Add weight to column so that elements inside it stay centered
        root.grid_columnconfigure(0, weight=1)

        # Title
        self.title_label = ttk.Label(master=root, text="Kg to Lbs converter", font="Arial 26")
        self.title_label.grid(column=0, row=0, pady=20)

        # Input frame
        self.input_frame = ttk.Frame(master=root)

        # Input: Kgs
        self.input_kg = tk.DoubleVar()
        self.input_frame = ttk.Frame(master=root)
        self.input_label_kg = ttk.Label(master=self.input_frame, text="KG: ")
        self.input_field_kg = ttk.Entry(master=self.input_frame, textvariable=self.input_kg)

        # Input: Lbs
        self.input_lbs = tk.DoubleVar()
        self.input_label_lbs = ttk.Label(master=self.input_frame, text="LBS: ")
        self.input_field_lbs = ttk.Entry(master=self.input_frame, textvariable=self.input_lbs)

        # Place inputs
        self.input_frame.grid(column=0, row=1, pady=10)
        self.input_label_kg.grid(column=0, row=0, pady=10)
        self.input_field_kg.grid(column=1, row=0)
        self.input_label_lbs.grid(column=0, row=1)
        self.input_field_lbs.grid(column=1, row=1)
        
        # Button
        self.convert_button = ttk.Button(master=root, text="Convert", command=self.convert)
        self.convert_button.grid(column=0, row=2)
 

    def convert(self):
        kg = self.input_kg.get()
        lbs = self.input_lbs.get()
        

        print(f"Converted {kg} kgs to {lbs} lbs.")
        



window = tk.Tk()
converter = KgToLbsConverter(window)
window.mainloop()