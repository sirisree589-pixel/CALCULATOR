import tkinter as tk

window = tk.Tk()
window.title("Simple Calculator")
window.resizable(False, False)
window.configure(bg="#1e1e2e")

display_var = tk.StringVar()
display_var.set("0")

display = tk.Entry(
    window,
    textvariable=display_var,
    font=("Arial", 28, "bold"),
    bg="#2e2e3e",
    fg="#ffffff",
    bd=0,
    justify="right",
    state="readonly",
    readonlybackground="#2e2e3e"
)
display.grid(row=0, column=0, columnspan=4, padx=15, pady=15, ipady=15, sticky="we")


current_input = ""
operator_clicked = False

def button_click(value):
    global current_input, operator_clicked

    if value == "C":
        current_input = ""
        display_var.set("0")

    elif value == "=":
        try:
            result = eval(current_input)
            
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            display_var.set(result)
            current_input = str(result)
        except:
            display_var.set("Error")
            current_input = ""

    elif value == "⌫":
        current_input = current_input[:-1]
        display_var.set(current_input if current_input else "0")

    else:
        current_input += str(value)
        display_var.set(current_input)


buttons = [
    ["C", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="],
]


def get_color(val):
    if val == "=":
        return "#f38ba8", "#ffffff"
    elif val in ["+", "-", "*", "/", "%"]:
        return "#cba6f7", "#1e1e2e"
    elif val in ["C", "⌫"]:
        return "#f9e2af", "#1e1e2e"
    else:
        return "#313244", "#ffffff"


for row_index, row in enumerate(buttons):
    for col_index, val in enumerate(row):
        bg, fg = get_color(val)
        btn = tk.Button(
            window,
            text=val,
            font=("Arial", 18, "bold"),
            bg=bg,
            fg=fg,
            activebackground=fg,
            activeforeground=bg,
            bd=0,
            width=4,
            height=2,
            cursor="hand2",
            command=lambda v=val: button_click(v)
        )
        btn.grid(row=row_index + 1, column=col_index, padx=6, pady=6)


window.mainloop()