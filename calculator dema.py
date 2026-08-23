import tkinter as tk

# Initialize the main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x450")
root.configure(bg="#202020")

# Global string to store calculations
expression = ""

# Function to update expression in the entry box
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# Function to evaluate the final expression
def equal_press():
    global expression
    try:
        # eval calculates the string expression directly
        total = str(eval(expression))
        equation.set(total)
        expression = total # Keep total for further operations
    except ZeroDivisionError:
        equation.set(" Error: Div by 0 ")
        expression = ""
    except Exception:
        equation.set(" Error ")
        expression = ""

# Function to clear the entry box
def clear():
    global expression
    expression = ""
    equation.set("")

# Variable to track the text display
equation = tk.StringVar()

# Display screen configuration
display = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, 
                   insertwidth=4, width=14, borderwidth=0, justify="right", 
                   bg="#2d2d2d", fg="#ffffff")
display.grid(columnspan=4, ipady=15, padx=10, pady=10, sticky="nsew")

# Configuration for buttons layout
button_config = {
    "font": ("Arial", 14), "fg": "#ffffff", "bg": "#333333", 
    "activebackground": "#444444", "activeforeground": "#ffffff", "borderwidth": 0
}

buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('C', 4, 0), ('0', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

# Configure grid weight so layout scales nicely
for i in range(5):
    root.rowconfigure(i, weight=1)
for i in range(4):
    root.columnconfigure(i, weight=1)

# Dynamically generate buttons on window layout
for (text, row, col) in buttons:
    if text == '=':
        action = equal_press
        bg_color = "#fe9505" # Distinct color for action buttons
    elif text == 'C':
        action = clear
        bg_color = "#a5a5a5"
        button_config["fg"] = "#000000"
    else:
        action = lambda x=text: press(x)
        bg_color = "#333333" if text.isdigit() else "#fe9505"
        button_config["fg"] = "#ffffff"

    btn = tk.Button(root, text=text, command=action, **{**button_config, "bg": bg_color})
    btn.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)

# Start the application loop
root.mainloop()
