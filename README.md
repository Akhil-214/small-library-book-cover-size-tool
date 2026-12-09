# Small Library Book-Cover Size Tool

## Project Description
The Small Library Book-Cover Size Tool is a Python Tkinter-based desktop application that helps users compare book dimensions with available cover sheet sizes and determine whether a selected cover sheet is suitable.

## Objectives
- Enter book width, height, and thickness.
- Select an available cover sheet size.
- Calculate the required cover dimensions.
- Check whether the selected cover fits the book.
- Display a visual cover sheet preview.
- Reset entered values easily.

## Technologies Used
- Python
- Tkinter
- ttk (Themed Tkinter Widgets)

## Features
1. Book Dimension Input
2. Cover Sheet Size Selection
3. Automatic Cover Fit Calculation
4. Graphical Cover Preview
5. Success and Warning Messages
6. Reset Functionality

## Available Cover Sizes

| Cover Type | Width | Height |
|---|---:|---:|
| Small Cover | 30 cm | 22 cm |
| Medium Cover | 42 cm | 30 cm |
| Large Cover | 60 cm | 42 cm |

## Installation and Execution

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

## Project Structure

```text
31_Small_Library_Book_Cover_Size_Tool/
│
├── main.py
└── README.md
```

## How to Use
1. Launch the application.
2. Enter book width, height, and thickness in centimetres.
3. Select Small, Medium, or Large Cover.
4. Click CHECK COVER FIT.
5. View the fit result and required dimensions.
6. Click RESET to clear the inputs.

## Expected Output
The application displays whether the selected cover sheet fits the book dimensions. It also provides a visual cover preview and calculated measurements.

## Conclusion
This project provides a simple and user-friendly solution for selecting suitable book-cover sheet sizes using Python and Tkinter.