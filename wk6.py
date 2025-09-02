import tkinter as tk
root = tk.Tk()
root.title("base")


def add():
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    sum = num1 + num2
    ThirdNumber.set("sum:" + str(sum))
    return 
def Minus():
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    Difference = num1  - num2
    ThirdNumber.set("Difference:" + str(Difference))
    return 
def Mul():
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    Product = num1  * num2
    ThirdNumber.set("Product:" + str(Product))
    return
def devide():
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    Demnomination = num1  /  num2
    ThirdNumber.set("Demnomination:" + str(Demnomination))
    return 

def Power():
    num1 = eval(FirstNumber.get())
    num2 = eval(SecondNumber.get())
    Power = num1  **  num2
    ThirdNumber.set("Power:" + str(Power))
    return 

 
MyFirstLable = tk.Label(root, text= "nNumber")
MyFirstLable.grid(row=0,column=0)


FirstNumber = tk.StringVar()
FirstEntry = tk.Entry(root, width = 5 , textvariable = FirstNumber)
FirstEntry.grid(row = 1 , column= 0)

SecondNumber = tk.StringVar()
SecondyEntry = tk.Entry(root, width = 5 , textvariable = SecondNumber)
SecondyEntry.grid(row = 1 , column= 2)

ThirdNumber = tk.StringVar()
ThridEntry= tk.Entry(root, state ="readonly", width = 20, textvariable = ThirdNumber) 
ThridEntry.grid(row= 3 , column = 0, columnspan = 3 , padx = 40, pady = 5)

btnAdd = tk.Button(root, text = "+", width = 3 , command = add)
btnAdd.grid(row = 0 , column = 1, padx = 15 )

btnMinus = tk.Button(root, text = "-", width = 3 , command = Minus)
btnMinus.grid(row = 0 , column = 2, padx = 15 )

btnMul = tk.Button(root, text = "*", width = 3 , command = Mul)
btnMul.grid(row = 0 , column = 3, padx = 15 )

btndevide = tk.Button(root, text = "/", width = 3 , command = devide)
btndevide.grid(row = 0 , column = 4, padx = 15 )

btnPower = tk.Button(root, text = "**", width = 3 , command = Power)
btnPower.grid(row = 0 , column = 5, padx = 15 )






root.mainloop()
