import tkinter as tk
from tkinter import filedialog, Menu, Listbox, ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import numpy as np

class MDIChild(ttk.Frame):
    def __init__(self, master, data=None, title="Demo Graph"):
        super().__init__(master, relief="raised", borderwidth=2)
        self.title = title
        self.master = master
        self.create_title_bar()
        self.create_graph(data)
        self.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
    def create_title_bar(self):
        title_frame = ttk.Frame(self)
        title_frame.pack(fill=tk.X)
        title_label = ttk.Label(title_frame, text=self.title, font=("Arial", 10, "bold"))
        title_label.pack(side=tk.LEFT, padx=5, pady=2)
        close_btn = ttk.Button(title_frame, text="×", width=3, command=self.close_window)
        close_btn.pack(side=tk.RIGHT, padx=5, pady=2)
        
    def close_window(self):
        self.destroy()

    def create_graph(self, data):
        if data is None:
            # Generate demo data
            x = np.linspace(0, 10, 100)
            y = np.sin(x)
        else:
            x, y = data
        
        # Create graph frame
        graph_frame = ttk.Frame(self)
        graph_frame.pack(fill=tk.BOTH, expand=True)
        
        fig, ax = plt.subplots(figsize=(6, 4), dpi=80)
        ax.plot(x, y, label="Demo Data", color="royalblue", linewidth=2)
        ax.set_title("Demo Graph")
        ax.set_xlabel("X Axis")
        ax.set_ylabel("Y Axis")
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

class MDIApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Python MDI Application Demo")
        self.geometry("1000x700")
        self.create_menu()
        self.create_layout()
        self.demo_child()

    def create_menu(self):
        menubar = Menu(self)
        filemenu = Menu(menubar, tearoff=0)
        filemenu.add_command(label="Open", command=self.open_file)
        menubar.add_cascade(label="File", menu=filemenu)
        self.config(menu=menubar)

    def create_layout(self):
        # Create main container
        main_frame = ttk.Frame(self)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Left panel for file list
        self.left_frame = ttk.Frame(main_frame, width=200)
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)
        self.left_frame.pack_propagate(False)  # Maintain fixed width
        
        ttk.Label(self.left_frame, text="File List", font=("Arial", 10, "bold")).pack(pady=5)
        self.file_listbox = Listbox(self.left_frame)
        self.file_listbox.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Right panel for MDI children
        self.mdi_frame = ttk.Frame(main_frame, relief="sunken", borderwidth=2)
        self.mdi_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # TODO: Add double-click event for future

    def open_file(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.file_listbox.insert(tk.END, file_path)
            # TODO: Open as MDI child in the future

    def demo_child(self):
        # Create a demo MDI child window with sample data
        MDIChild(self.mdi_frame)

if __name__ == "__main__":
    app = MDIApp()
    app.mainloop()
