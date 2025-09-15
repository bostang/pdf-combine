import os
from PyPDF2 import PdfMerger
import tkinter as tk
from tkinter import filedialog

def combine_pdfs_interactive():
    """
    Combines multiple PDF files selected by the user, allowing them to confirm and reorder the list.
    """
    root = tk.Tk()
    root.withdraw()

    input_files = filedialog.askopenfilenames(
        title="Select PDF files to combine",
        filetypes=[("PDF files", "*.pdf")]
    )

    if not input_files:
        print("No files were selected. Exiting.")
        return

    # Convert the tuple of file paths to a list for easier manipulation
    file_list = list(input_files)

    # Allow the user to determine the order
    print("--------------------------------------------------")
    print("Files selected for combination:")
    for i, file_path in enumerate(file_list):
        print(f"[{i+1}] {os.path.basename(file_path)}")
    print("--------------------------------------------------")

    reorder_choice = input("Do you want to change the order of the files? (yes/no): ").lower()

    if reorder_choice == 'yes':
        new_order_str = input("Enter the new order as a comma-separated list of numbers (e.g., 2,1,3): ")
        try:
            # Parse the new order and create a new ordered list
            new_indices = [int(x) - 1 for x in new_order_str.split(',')]
            
            # Check for valid indices
            if not all(0 <= idx < len(file_list) for idx in new_indices):
                raise IndexError("Invalid number in the sequence.")
            
            reordered_list = [file_list[i] for i in new_indices]
            file_list = reordered_list
            print("File order updated successfully!")
        except (ValueError, IndexError) as e:
            print(f"Error in reordering: {e}. Keeping the original order.")
    
    # Use the final file list (either original or reordered)
    final_input_files = file_list
    
    output_file = filedialog.asksaveasfilename(
        defaultextension=".pdf",
        title="Save the combined PDF as",
        filetypes=[("PDF files", "*.pdf")]
    )

    if not output_file:
        print("No output filename provided. Exiting.")
        return

    merger = PdfMerger()

    try:
        for pdf_file in final_input_files:
            merger.append(pdf_file)
            print(f"Appended: {os.path.basename(pdf_file)}")

        with open(output_file, 'wb') as f:
            merger.write(f)

        print(f"\n✅ Successfully combined {len(final_input_files)} PDFs into {output_file}!")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        merger.close()

if __name__ == "__main__":
    combine_pdfs_interactive()