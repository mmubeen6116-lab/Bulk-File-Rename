import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os

# -----------------------------
# MAIN WINDOW
# -----------------------------

root = tk.Tk()
root.title("Bulk File Renamer")
root.geometry("1000x650")
root.configure(bg="#101820")
root.minsize(850, 550)

files = []
old_names = []
last_changes = []

# -----------------------------
# FUNCTIONS
# -----------------------------

def choose_folder():
    global files

    folder = filedialog.askdirectory()

    if not folder:
        return

    files.clear()
    old_names.clear()

    for file in os.listdir(folder):
        path = os.path.join(folder, file)

        if os.path.isfile(path):
            files.append(path)

    folder_label.config(text=folder)

    show_files()


def show_files(preview=False):

    for item in table.get_children():
        table.delete(item)

    prefix = prefix_entry.get()
    find_text = find_entry.get()
    replace_text = replace_entry.get()
    mode = case_box.get()

    for number, path in enumerate(files, 1):

        old_name = os.path.basename(path)

        name, extension = os.path.splitext(old_name)

        # Replace
        if find_text:
            name = name.replace(find_text, replace_text)

        # Case
        if mode == "UPPERCASE":
            name = name.upper()

        elif mode == "lowercase":
            name = name.lower()

        # Prefix + number
        new_name = f"{prefix}{number}_{name}{extension}"

        table.insert(
            "",
            "end",
            values=(number, old_name, new_name)
        )


def rename_files():

    if not files:
        messagebox.showwarning(
            "No Folder",
            "Please select a folder first."
        )
        return

    prefix = prefix_entry.get()
    find_text = find_entry.get()
    replace_text = replace_entry.get()
    mode = case_box.get()

    changes = []

    new_names = []

    # -----------------------------
    # CREATE NEW NAMES
    # -----------------------------

    for number, path in enumerate(files, 1):

        old_name = os.path.basename(path)

        name, extension = os.path.splitext(old_name)

        if find_text:
            name = name.replace(find_text, replace_text)

        if mode == "UPPERCASE":
            name = name.upper()

        elif mode == "lowercase":
            name = name.lower()

        new_name = f"{prefix}{number}_{name}{extension}"

        new_names.append(new_name)

    # -----------------------------
    # CHECK DUPLICATES
    # -----------------------------

    if len(new_names) != len(set(new_names)):

        messagebox.showerror(
            "Duplicate Names",
            "Some new names are duplicate."
        )
        return

    # -----------------------------
    # RENAME
    # -----------------------------

    try:

        for path, new_name in zip(files, new_names):

            folder = os.path.dirname(path)

            new_path = os.path.join(
                folder,
                new_name
            )

            if os.path.abspath(path) != os.path.abspath(new_path):

                os.rename(path, new_path)

                changes.append(
                    (new_path, path)
                )

        last_changes.clear()
        last_changes.extend(changes)

        # Update file paths
        files.clear()

        for new_path, old_path in changes:
            files.append(new_path)

        show_files()

        messagebox.showinfo(
            "Success",
            f"{len(changes)} files renamed successfully!"
        )

    except Exception as e:

        messagebox.showerror(
            "Error",
            str(e)
        )


def undo_rename():

    if not last_changes:

        messagebox.showinfo(
            "Undo",
            "Nothing to undo."
        )
        return

    try:

        for new_path, old_path in reversed(last_changes):

            if os.path.exists(new_path):

                os.rename(
                    new_path,
                    old_path
                )

        last_changes.clear()

        choose_folder()

        messagebox.showinfo(
            "Undo Complete",
            "Last rename operation has been undone."
        )

    except Exception as e:

        messagebox.showerror(
            "Undo Error",
            str(e)
        )


def clear_options():

    prefix_entry.delete(0, tk.END)
    find_entry.delete(0, tk.END)
    replace_entry.delete(0, tk.END)

    case_box.set("Original")

    show_files()


# -----------------------------
# TITLE
# -----------------------------

title = tk.Label(
    root,
    text="🚀 ADVANCED BULK FILE RENAMER",
    font=("Arial", 25, "bold"),
    bg="#101820",
    fg="white"
)

title.pack(pady=20)


subtitle = tk.Label(
    root,
    text="Rename hundreds of files quickly and safely",
    font=("Arial", 11),
    bg="#101820",
    fg="#aaaaaa"
)

subtitle.pack()


# -----------------------------
# FOLDER AREA
# -----------------------------

folder_frame = tk.Frame(
    root,
    bg="#1b2630"
)

folder_frame.pack(
    fill="x",
    padx=25,
    pady=20
)

choose_button = tk.Button(
    folder_frame,
    text="📁 SELECT FOLDER",
    font=("Arial", 11, "bold"),
    bg="#2979ff",
    fg="white",
    bd=0,
    padx=20,
    pady=10,
    command=choose_folder
)

choose_button.pack(
    side="left",
    padx=10,
    pady=10
)

folder_label = tk.Label(
    folder_frame,
    text="No folder selected",
    bg="#1b2630",
    fg="#cccccc",
    font=("Arial", 10)
)

folder_label.pack(
    side="left",
    padx=10
)


# -----------------------------
# OPTIONS
# -----------------------------

options = tk.Frame(
    root,
    bg="#1b2630"
)

options.pack(
    fill="x",
    padx=25
)

# Prefix
tk.Label(
    options,
    text="Prefix:",
    bg="#1b2630",
    fg="white"
).grid(
    row=0,
    column=0,
    padx=8,
    pady=12
)

prefix_entry = tk.Entry(
    options,
    width=18,
    font=("Arial", 10)
)

prefix_entry.grid(
    row=0,
    column=1,
    padx=8
)

prefix_entry.insert(
    0,
    "File_"
)


# Find
tk.Label(
    options,
    text="Find:",
    bg="#1b2630",
    fg="white"
).grid(
    row=0,
    column=2,
    padx=8
)

find_entry = tk.Entry(
    options,
    width=18,
    font=("Arial", 10)
)

find_entry.grid(
    row=0,
    column=3,
    padx=8
)


# Replace
tk.Label(
    options,
    text="Replace:",
    bg="#1b2630",
    fg="white"
).grid(
    row=0,
    column=4,
    padx=8
)

replace_entry = tk.Entry(
    options,
    width=18,
    font=("Arial", 10)
)

replace_entry.grid(
    row=0,
    column=5,
    padx=8
)


# Case
tk.Label(
    options,
    text="Case:",
    bg="#1b2630",
    fg="white"
).grid(
    row=1,
    column=0,
    padx=8,
    pady=12
)

case_box = ttk.Combobox(
    options,
    values=[
        "Original",
        "UPPERCASE",
        "lowercase"
    ],
    state="readonly",
    width=16
)

case_box.grid(
    row=1,
    column=1
)

case_box.set("Original")


# Preview
preview_button = tk.Button(
    options,
    text="👀 PREVIEW",
    bg="#673ab7",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=0,
    padx=15,
    pady=7,
    command=lambda: show_files(True)
)

preview_button.grid(
    row=1,
    column=2,
    padx=8
)


# Rename
rename_button = tk.Button(
    options,
    text="✏️ RENAME",
    bg="#00c853",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=0,
    padx=15,
    pady=7,
    command=rename_files
)

rename_button.grid(
    row=1,
    column=3,
    padx=8
)


# Undo
undo_button = tk.Button(
    options,
    text="↩ UNDO",
    bg="#ff5252",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=0,
    padx=15,
    pady=7,
    command=undo_rename
)

undo_button.grid(
    row=1,
    column=4,
    padx=8
)


# Clear
clear_button = tk.Button(
    options,
    text="CLEAR",
    bg="#455a64",
    fg="white",
    font=("Arial", 10, "bold"),
    bd=0,
    padx=15,
    pady=7,
    command=clear_options
)

clear_button.grid(
    row=1,
    column=5,
    padx=8
)


# -----------------------------
# FILE TABLE
# -----------------------------

table_frame = tk.Frame(
    root,
    bg="#101820"
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="#1b2630",
    foreground="white",
    fieldbackground="#1b2630",
    rowheight=32,
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background="#263238",
    foreground="white",
    font=("Arial", 10, "bold")
)

table = ttk.Treeview(
    table_frame,
    columns=(
        "No",
        "Old Name",
        "New Name"
    ),
    show="headings"
)

table.heading(
    "No",
    text="#"
)

table.heading(
    "Old Name",
    text="OLD FILE NAME"
)

table.heading(
    "New Name",
    text="NEW FILE NAME"
)

table.column(
    "No",
    width=60,
    anchor="center"
)

table.column(
    "Old Name",
    width=350
)

table.column(
    "New Name",
    width=450
)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=table.yview
)

table.configure(
    yscrollcommand=scrollbar.set
)

table.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# -----------------------------
# START
# -----------------------------

root.mainloop()