import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from Report_Generator import build_report

class DiskSpaceReport(tk.Tk):
    def __init__(self):
        super().__init__()

        # Window dimensions
        w = 500
        h = 200

        # get screen width and height
        ws = self.winfo_screenwidth() # width of the screen
        hs = self.winfo_screenheight() # height of the screen

        # calculate x and y coordinates for the Tk root window
        x = (ws/2) - (w/2)
        y = (hs/2) - (h/2)

        # set the dimensions of the screen 
        # and where it is placed
        self.geometry('%dx%d+%d+%d' % (w, h, x, y))
        
        # Set the title of the window
        self.title("Disk Space Report Generator")

        # File path variables
        self.data_filepath = tk.StringVar(value="No File Selected")
        self.device_filepath = tk.StringVar(value="No File Selected")

        #Configure grid for widget placement
        self.configure_grid()

        # Create and place the widgets
        self.setup_widgets()

    def configure_grid(self):
        # Configure the rows and columns to stretch
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

    def setup_widgets(self):
        # Labels and Entry widgets
        ttk.Label(self, text="Data Source:").grid(column=0, row=0, padx=10, pady=5, sticky='W')
        self.data_label = ttk.Label(self, textvariable=self.data_filepath, wraplength=380)
        self.data_label.grid(column=1, row=0, columnspan=2, padx=10, pady=5, sticky='EW')
        ttk.Button(self, text="Choose File", command=self.data_onClick).grid(column=0, row=1, columnspan=2, padx=10, pady=5, sticky='EW')

        ttk.Label(self, text="Device List:").grid(column=0, row=2, padx=10, pady=5, sticky='W')
        self.devices_label = ttk.Label(self, textvariable=self.device_filepath, wraplength=380)
        self.devices_label.grid(column=1, row=2, columnspan=2, padx=10, pady=5, sticky='EW')
        ttk.Button(self, text="Choose File", command=self.devices_onClick).grid(column=0, row=3, columnspan=2, padx=10, pady=5, sticky='EW')

        ttk.Button(self, text="Generate Report", command=self.generate_onClick).grid(column=0, row=4, columnspan=2, padx=10, pady=5, sticky='EW')


    ############
    # Functions
    ############

    def choose_file(self,allowed_files):
            # Open file dialog to select a file
            file_path = filedialog.askopenfilename(
                title="Select a File",
                filetypes=allowed_files#[("csv files", "*.csv")]
            )

            # If a file is selected
            if file_path:
                return file_path
            else:
                print("No file selected")
    
    def data_onClick(self):
        #self.data_file.config(text=f"{self.choose_file()}")
        self.data_filepath.set(self.choose_file([("csv files", "*.csv")]))
    
    def devices_onClick(self):
        #self.devices_file.config(text=f"{self.choose_file()}")
        self.device_filepath.set(self.choose_file([("excel files", "*.xlsx")]))

    def generate_onClick(self):
        result = build_report(self.device_filepath.get(),self.data_filepath.get())
        if result['Success']:
            messagebox.showinfo("Report Complete",f"Report created at {result['Message']}")
        else:
            messagebox.showerror("Report Failed",f"Report failed with error:\n{result['Message']}")

if __name__ == "__main__":
    app = DiskSpaceReport()
    app.mainloop()