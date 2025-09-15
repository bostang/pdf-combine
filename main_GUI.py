import os
from PyPDF2 import PdfMerger
import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from tkinter import ttk

class PDFCombinerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("PDF Combiner")
        self.root.geometry("600x450")
        self.root.resizable(False, False)
        
        # Configure styles
        style = ttk.Style()
        style.configure("TButton", padding=6, font=('Arial', 10))
        style.configure("TLabel", font=('Arial', 10))
        
        self.file_list = []

        self.create_widgets()

    def create_widgets(self):
        # Frame for buttons
        button_frame = ttk.Frame(self.root, padding="10")
        button_frame.pack(fill=tk.X, expand=False)
        
        # Add Files Button
        add_btn = ttk.Button(button_frame, text="Add Files", command=self.add_files)
        add_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Remove Selected Button
        remove_btn = ttk.Button(button_frame, text="Remove Selected", command=self.remove_selected)
        remove_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Reorder Buttons
        move_up_btn = ttk.Button(button_frame, text="Move Up", command=self.move_up)
        move_up_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        move_down_btn = ttk.Button(button_frame, text="Move Down", command=self.move_down)
        move_down_btn.pack(side=tk.LEFT, padx=5, pady=5)
        
        # Listbox to display and manage files
        listbox_frame = ttk.Frame(self.root, padding="10")
        listbox_frame.pack(fill=tk.BOTH, expand=True)
        
        self.listbox = tk.Listbox(listbox_frame, selectmode=tk.SINGLE, height=15)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        scrollbar = ttk.Scrollbar(listbox_frame, orient=tk.VERTICAL, command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)
        
        # Status Label
        self.status_label = ttk.Label(self.root, text="Ready to combine PDFs.")
        self.status_label.pack(side=tk.BOTTOM, fill=tk.X, pady=5, padx=10)
        
        # Combine Button
        combine_btn = ttk.Button(self.root, text="Combine PDFs", command=self.combine_pdfs)
        combine_btn.pack(pady=10)

    def add_files(self):
        file_paths = filedialog.askopenfilenames(
            title="Select PDF files to add",
            filetypes=[("PDF files", "*.pdf")]
        )
        if file_paths:
            for path in file_paths:
                if path not in self.file_list:
                    self.file_list.append(path)
                    self.listbox.insert(tk.END, os.path.basename(path))
            self.status_label.config(text=f"{len(file_paths)} files added.")

    def remove_selected(self):
        try:
            selected_index = self.listbox.curselection()[0]
            self.listbox.delete(selected_index)
            self.file_list.pop(selected_index)
            self.status_label.config(text="File removed.")
        except IndexError:
            messagebox.showwarning("No Selection", "Please select a file to remove.")
            
    def move_up(self):
        try:
            selected_index = self.listbox.curselection()[0]
            if selected_index > 0:
                self.listbox.delete(selected_index)
                file_path = self.file_list.pop(selected_index)
                self.listbox.insert(selected_index - 1, os.path.basename(file_path))
                self.file_list.insert(selected_index - 1, file_path)
                self.listbox.selection_set(selected_index - 1)
                self.status_label.config(text="File moved up.")
        except IndexError:
            messagebox.showwarning("No Selection", "Please select a file to move.")

    def move_down(self):
        try:
            selected_index = self.listbox.curselection()[0]
            if selected_index < len(self.file_list) - 1:
                self.listbox.delete(selected_index)
                file_path = self.file_list.pop(selected_index)
                self.listbox.insert(selected_index + 1, os.path.basename(file_path))
                self.file_list.insert(selected_index + 1, file_path)
                self.listbox.selection_set(selected_index + 1)
                self.status_label.config(text="File moved down.")
        except IndexError:
            messagebox.showwarning("No Selection", "Please select a file to move.")

    def combine_pdfs(self):
        if not self.file_list:
            messagebox.showwarning("No Files", "Please add files to combine.")
            return

        output_file = filedialog.asksaveasfilename(
            defaultextension=".pdf",
            title="Save the combined PDF as",
            filetypes=[("PDF files", "*.pdf")]
        )

        if not output_file:
            self.status_label.config(text="Combine operation canceled.")
            return

        merger = PdfMerger()
        self.status_label.config(text="Combining files...")
        self.root.update()

        try:
            for pdf_file in self.file_list:
                merger.append(pdf_file)
            
            with open(output_file, 'wb') as f:
                merger.write(f)

            merger.close()
            messagebox.showinfo("Success", f"Successfully combined {len(self.file_list)} PDFs into {os.path.basename(output_file)}!")
            self.status_label.config(text="Ready.")
            
            # Clear the list after successful combination
            self.file_list = []
            self.listbox.delete(0, tk.END)

        except Exception as e:
            merger.close()
            messagebox.showerror("Error", f"An error occurred: {e}")
            self.status_label.config(text="Error occurred.")

if __name__ == "__main__":
    root = tk.Tk()
    app = PDFCombinerApp(root)
    root.mainloop()