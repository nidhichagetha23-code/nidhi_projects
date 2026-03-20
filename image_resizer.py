from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image
import os

# Function to select input folder
def select_input_folder():
    global input_folder
    input_folder = filedialog.askdirectory()
    input_label.config(text=input_folder)

# Function to select output folder
def select_output_folder():
    global output_folder
    output_folder = filedialog.askdirectory()
    output_label.config(text=output_folder)

# Main resize function
def resize_images():
    try:
        width = int(width_entry.get())
        height = int(height_entry.get())
        format_selected = format_var.get()

        count = 0

        for file in os.listdir(input_folder):
            if file.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
                img_path = os.path.join(input_folder, file)
                img = Image.open(img_path)

                # Resize
                img = img.resize((width, height), Image.LANCZOS)

                # Save format
                name = os.path.splitext(file)[0]
                output_path = os.path.join(output_folder, name + "." + format_selected.lower())

                if format_selected == "JPG":
                    img = img.convert("RGB")

                img.save(output_path, quality=95)

                count += 1

        messagebox.showinfo("Done", f"{count} images processed successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))

# GUI setup
root = Tk()
root.title("Bulk Image Resizer")
root.geometry("400x400")

input_folder = ""
output_folder = ""

Label(root, text="Bulk Image Resizer Tool", font=("Arial", 14)).pack(pady=10)

Button(root, text="Select Input Folder", command=select_input_folder).pack(pady=5)
input_label = Label(root, text="No folder selected", wraplength=300)
input_label.pack()

Button(root, text="Select Output Folder", command=select_output_folder).pack(pady=5)
output_label = Label(root, text="No folder selected", wraplength=300)
output_label.pack()

Label(root, text="Width").pack()
width_entry = Entry(root)
width_entry.pack()

Label(root, text="Height").pack()
height_entry = Entry(root)
height_entry.pack()

Label(root, text="Select Format").pack()
format_var = StringVar(value="JPG")
OptionMenu(root, format_var, "JPG", "PNG", "WEBP").pack()

Button(root, text="Start Resizing", command=resize_images, bg="green", fg="white").pack(pady=20)

root.mainloop()