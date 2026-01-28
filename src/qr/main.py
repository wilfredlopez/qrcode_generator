import os
import tkinter as tk
from tkinter import filedialog

import qrcode


def open_file_dialog():
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)  # Brings the folder picker to the front
    folder = filedialog.askdirectory()
    root.destroy()  # Properly close the hidden window
    return folder


def main():
    data = input("Enter the text or URL: ").strip()
    filename = input("Enter a filename to save as: ").strip()
    if not filename.endswith(".jpg"):
        filename = filename + ".jpg"

    qr = qrcode.QRCode(box_size=50, border=4)
    qr.add_data(data)
    image = qr.make_image(fill_color="black", back_color="white")
    # 3. Get path
    print("Please select a save folder...")
    output_path = open_file_dialog()
    output_path = os.path.join(output_path, filename)
    image.save(output_path)
    print(f"QR Code saved as {output_path}")


if __name__ == "__main__":
    main()
