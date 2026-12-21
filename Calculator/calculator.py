import tkinter

button_values = [
    ["AC","+/-","%","÷"],
    ["7","8","9","x"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["0",".","√","="]
]

right_symbols = ["÷","x","-","+ "]
top_symbols = ["AC","+/-","%"]

# window setup 
window = tkinter.Tk()
window.title('Claculator')
window.resizable(False,False)
window.mainloop()