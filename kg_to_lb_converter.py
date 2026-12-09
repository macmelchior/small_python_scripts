import tkinter as tk
from tkinter import ttk

# 1kg = 2.205 lb

class KgToLbsConverter:
    def __init__(self, root):
        root.title("Kg to Lbs converter")
        root.geometry("=400x400")
        # Add weight to column so that elements inside it stay centered
        root.grid_columnconfigure(0, weight=1)

        # Title
        self.title_label = ttk.Label(master=root, text="Kg to Lbs converter", font="Arial 26")
        self.title_label.grid(column=0, row=0, pady=20)

        # Input
        self.input_int = tk.IntVar()
        self.input_frame = ttk.Frame(master=root)
        self.input_field = ttk.Entry(master=self.input_frame, textvariable=self.input_int)
        
        # Button
        self.convert_button = ttk.Button(master=self.input_frame, text="Convert", command=self.convert)
        
        self.input_frame.grid(column=0, row=1, pady=20)
        self.input_field.grid(column=0, row=0, padx=20)
        self.convert_button.grid(column=1, row=0)

        # Output
        self.output_double = tk.DoubleVar()
        self.output_label = ttk.Label(master=root, font="Arial 26", textvariable=self.output_double)
        self.output_label.grid(column=0, row=2)

    def convert(self):
        kg = self.input_int.get()
        lbs = kg * 2.205
        self.output_double.set(lbs)

        print(f"Converted {kg} kgs to {lbs} lbs.")
        



window = tk.Tk()
converter = KgToLbsConverter(window)
window.mainloop()