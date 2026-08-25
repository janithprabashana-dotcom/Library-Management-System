import customtkinter as ctk
from tkinter import messagebox

class BookDialog(ctk.CTkToplevel):
    def __init__(self, parent, book_data=None):
        super().__init__(parent)
        self.parent = parent
        self.book_data = book_data
        self.result = False
        self.title_data = ""
        self.author_data = ""
        self.year_data = None
        self.copies_data = 1
        
        if book_data:
            self.title("✏️ Edit Book")
        else:
            self.title("📖 Add New Book")
        
        self.geometry("600x640")
        self.resizable(False, False)
        self.grab_set()
        self.transient(parent)
        self.focus_force()
        
        self.setup_ui()
        if book_data:
            self.populate_fields()
    
    def setup_ui(self):
        container = ctk.CTkFrame(self, fg_color="#f7f5f9", corner_radius=16)
        container.pack(fill="both", expand=True, padx=0, pady=0)
        
        header_frame = ctk.CTkFrame(container, fg_color="#7c6a9e", corner_radius=16)
        header_frame.pack(fill="x", padx=0, pady=0)
        
        ctk.CTkLabel(
            header_frame,
            text="📖 Book Details",
            font=ctk.CTkFont(size=26, weight="bold"),
            text_color="#ffffff"
        ).pack(pady=25)
        
        form_frame = ctk.CTkFrame(container, fg_color="transparent")
        form_frame.pack(fill="both", expand=True, padx=45, pady=30)
        
        fields = [
            ("title", "📕 Title *"),
            ("author", "✍️ Author *"),
            ("year", "📅 Year"),
            ("copies", "📚 Copies")
        ]
        
        self.inputs = {}
        
        for key, label_text in fields:
            frame = ctk.CTkFrame(form_frame, fg_color="transparent")
            frame.pack(fill="x", pady=10)
            
            ctk.CTkLabel(
                frame,
                text=label_text,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color="#7c6a9e"
            ).pack(anchor="w", pady=(0, 5))
            
            widget = ctk.CTkEntry(
                frame,
                height=45,
                font=ctk.CTkFont(size=15),
                corner_radius=8,
                border_color="#dcd8e6",
                border_width=2,
                fg_color="#ffffff",
                text_color="#2d2a3a"
            )
            
            if key == "year":
                widget.insert(0, "2024")
            elif key == "copies":
                widget.insert(0, "1")
            
            widget.pack(fill="x", pady=(0, 0))
            self.inputs[key] = widget
        
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
        btn_frame.pack(pady=25)
        
        self.btn_save = ctk.CTkButton(
            btn_frame,
            text="💾 Save Book",
            command=self.save,
            height=48,
            width=180,
            font=ctk.CTkFont(size=15, weight="bold"),
            corner_radius=10,
            fg_color="#7c6a9e",
            hover_color="#5a4a7a",
            text_color="#ffffff",
            border_width=0
        )
        self.btn_save.pack(side="left", padx=10)
        
        self.btn_cancel = ctk.CTkButton(
            btn_frame,
            text="Cancel",
            command=self.destroy,
            height=48,
            width=130,
            font=ctk.CTkFont(size=15),
            corner_radius=10,
            fg_color="#f0ecf5",
            hover_color="#e4dcee",
            text_color="#5a4a7a",
            border_width=1,
            border_color="#dcd8e6"
        )
        self.btn_cancel.pack(side="left", padx=10)
    
    def populate_fields(self):
        data = self.book_data
        self.inputs['title'].insert(0, data['title'])
        self.inputs['author'].insert(0, data['author'])
        self.inputs['year'].delete(0, 'end')
        self.inputs['year'].insert(0, str(data['year'] or 2024))
        self.inputs['copies'].delete(0, 'end')
        self.inputs['copies'].insert(0, str(data['copies'] or 1))
    
    def save(self):
        title = self.inputs['title'].get().strip()
        author = self.inputs['author'].get().strip()
        
        if not title or not author:
            messagebox.showerror("Validation Error", "Title and Author are required fields!")
            return
        
        self.title_data = title
        self.author_data = author
        self.year_data = int(self.inputs['year'].get()) if self.inputs['year'].get().isdigit() else None
        self.copies_data = int(self.inputs['copies'].get()) if self.inputs['copies'].get().isdigit() else 1
        
        self.result = True
        self.destroy()
    
    def get_data(self):
        return {
            'title': self.title_data,
            'author': self.author_data,
            'year': self.year_data,
            'copies': self.copies_data
        }