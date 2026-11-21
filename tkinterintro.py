import tkinter as tk
root = tk.Tk()

label1=tk.Label(root, text="First Name").grid(row=0, column=0)
label2=tk.Label(root, text="Last Name").grid(row=1, column=0)

entry1=tk.Entry()
entry2=tk.Entry()
entry1.grid(row=0, column=1)
entry2.grid(row=1, column=1)

button=tk.Button(root, text="end", command=root.destroy).grid(row=2, column=0)

root.mainloop()