# PDF Combiner App

This is a simple, cross-platform application for combining multiple PDF files into a single document. It offers both a command-line interface (CLI) and a graphical user interface (GUI) to give you flexibility in how you manage your files.

-----

## Features

* **GUI Version (`gui_app.py`)**: A user-friendly graphical interface that allows you to add, remove, and reorder files with simple button clicks before combining them.
* **CLI Version (`main.py`)**: A terminal-based script for quick and interactive merging. It prompts you to select files and then lets you specify a custom order for the final output.
* **Executable (`.exe`)**: A standalone executable file is provided in the `dist/` directory, allowing users to run the application without needing to install Python or any dependencies.

-----

## Getting Started

### Prerequisites

To run the Python scripts directly, you must have **Python 3.x** installed on your system.

You also need to install the core library used for PDF manipulation:

```bash
pip install PyPDF2
```

### Running the Application

#### CLI Version

To use the command-line interface, navigate to the project directory in your terminal and run the `main.py` script:

```bash
python main.py
```

The script will open a file dialog for you to select your PDF files. After selection, it will print the file list and prompt you to reorder them if needed.

#### GUI Version

To use the graphical interface, run the `gui_app.py` script:

```bash
python gui_app.py
```

A window will appear with buttons to add files, remove them, and change their order using "Move Up" and "Move Down" buttons.

#### Executable Version

If you have the executable file (created using PyInstaller), you can run the application by simply double-clicking it. The executable is located in the `dist/` folder.

-----

## Building the Executable

The executable is built using **PyInstaller**. To create your own standalone version, ensure you have PyInstaller installed:

```bash
pip install pyinstaller
```

Then, run the following command in your terminal from the project's root directory:

```bash
pyinstaller --onefile --noconsole gui_app.py
```

This will create a single executable file in the `dist/` folder, which can be shared and run on other machines without Python.

-----

## License

This project is open-source.
