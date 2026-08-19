from tkinter import messagebox
def import_PIL():
    try:
        from PIL import Image, ImageTk
    except ImportError:
        messagebox.showerror("Dependency Missing", "Pillow library not found.\nPlease install dependencies by running:\n\nuv sync")
        exit()
    return Image, ImageTk
    
        
