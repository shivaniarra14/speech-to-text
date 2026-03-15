import tkinter as tk
from recognizer import recognize_speech

def start_recording():
    text = recognize_speech()
    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, text)

app = tk.Tk()
app.title("Speech to Text Converter")
app.geometry("500x300")

title = tk.Label(app, text="Speech to Text", font=("Arial",16))
title.pack(pady=10)

record_button = tk.Button(app, text="Start Speaking", command=start_recording)
record_button.pack(pady=10)

output_text = tk.Text(app, height=8, width=50)
output_text.pack(pady=10)

app.mainloop()