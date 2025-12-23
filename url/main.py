from tkinter import messagebox, Tk
from socket import getfqdn

root=Tk()
root.withdraw()

ip=getfqdn()

messagebox.showinfo("Trigger Rick Roll", f"To trigger the rickroll go to this site on a diffrent pc: http://{ip}:5000")
root.destroy()