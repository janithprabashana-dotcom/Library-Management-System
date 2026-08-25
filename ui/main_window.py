import customtkinter as ctk
from tkinter import messagebox, ttk
from database.db_manager import LibraryDB
from ui.dialogs import BookDialog
import csv
from datetime import datetime

ctk.set_appearance_mode("light")
ctk.set_default_color_theme("green")

class LibraryApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = LibraryDB(
            host="localhost",
            user="root",
            password="Janith123@",
            database="library_db"
        )
        self.title("📚 Library Management System")
        self.geometry("1500x920")
        self.minsize(1300, 820)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        self.setup_ui()
        self.load_books()
    
    def setup_ui(self):
        main_frame = ctk.CTkFrame(self, fg_color="#f5f0f8")
        main_frame.grid(row=0, column=0, padx=0, pady=0, sticky="nsew")
        main_frame.grid_columnconfigure(0, weight=1)
        main_frame.grid_rowconfigure(2, weight=1)
        
        row = 0
        
    
        header_frame = ctk.CTkFrame(
            main_frame, 
            fg_color="#ffffff",
            height=170,
            corner_radius=0
        )
        header_frame.grid(row=row, column=0, padx=0, pady=0, sticky="ew")
        header_frame.grid_columnconfigure(0, weight=1)
        header_frame.grid_propagate(False)
        
        accent_bar = ctk.CTkFrame(
            header_frame,
            fg_color="#7c6a9e",
            height=6,
            corner_radius=0
        )
        accent_bar.grid(row=0, column=0, sticky="ew")
        
        accent_bar2 = ctk.CTkFrame(
            header_frame,
            fg_color="#6a9e8a",
            height=3,
            corner_radius=0
        )
        accent_bar2.grid(row=1, column=0, sticky="ew")
        
        wave_frame = ctk.CTkFrame(
            header_frame,
            fg_color="#f0ecf5",
            height=30,
            corner_radius=0
        )
        wave_frame.grid(row=2, column=0, sticky="ew")
        
        header_inner = ctk.CTkFrame(header_frame, fg_color="transparent")
        header_inner.grid(row=3, column=0, padx=45, pady=(8, 12), sticky="ew")
        header_inner.grid_columnconfigure(0, weight=1)
        
        title_container = ctk.CTkFrame(header_inner, fg_color="transparent")
        title_container.grid(row=0, column=0, sticky="w")
        
        accent_line = ctk.CTkFrame(
            title_container, 
            fg_color="#7c6a9e",
            width=4,
            height=52,
            corner_radius=2
        )
        accent_line.pack(side="left", padx=(0, 15))
        
        title_text_frame = ctk.CTkFrame(title_container, fg_color="transparent")
        title_text_frame.pack(side="left", fill="y")
        
        title_label = ctk.CTkLabel(
            title_text_frame,
            text="Library Management",
            font=ctk.CTkFont(size=34, weight="bold"),
            text_color="#2d2a3a"
        )
        title_label.pack(anchor="w")
        
        subtitle_container = ctk.CTkFrame(title_text_frame, fg_color="transparent")
        subtitle_container.pack(anchor="w", pady=(2, 0))
        
        ctk.CTkLabel(
            subtitle_container,
            text="◆",
            font=ctk.CTkFont(size=10),
            text_color="#7c6a9e"
        ).pack(side="left", padx=(0, 8))
        
        ctk.CTkLabel(
            subtitle_container,
            text="Professional Book Management System",
            font=ctk.CTkFont(size=15),
            text_color="#6a6680"
        ).pack(side="left")
        
        ctk.CTkLabel(
            subtitle_container,
            text="◆",
            font=ctk.CTkFont(size=10),
            text_color="#6a9e8a"
        ).pack(side="left", padx=(8, 0))
        
        divider = ctk.CTkFrame(
            header_inner,
            fg_color="#e8e4ee",
            width=1,
            height=60
        )
        divider.grid(row=0, column=1, padx=30, sticky="e")
        
        stats_container = ctk.CTkFrame(
            header_inner,
            fg_color="transparent"
        )
        stats_container.grid(row=0, column=2, sticky="e")
        
        ctk.CTkLabel(
            stats_container,
            text="📊 COLLECTION OVERVIEW",
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#7c6a9e"
        ).pack(anchor="e", pady=(0, 6))
        
        stats_row = ctk.CTkFrame(stats_container, fg_color="transparent")
        stats_row.pack()
        
        total_card = ctk.CTkFrame(
            stats_row,
            fg_color="#f7f5f9",
            corner_radius=12,
            width=150,
            height=60,
            border_width=1,
            border_color="#e8e4ee"
        )
        total_card.pack(side="left", padx=(0, 10))
        total_card.pack_propagate(False)
        
        total_inner = ctk.CTkFrame(total_card, fg_color="transparent")
        total_inner.pack(fill="both", expand=True, padx=15, pady=8)
        
        ctk.CTkLabel(
            total_inner,
            text="📚",
            font=ctk.CTkFont(size=18)
        ).pack(side="left", padx=(0, 8))
        
        total_text_frame = ctk.CTkFrame(total_inner, fg_color="transparent")
        total_text_frame.pack(side="left")
        
        self.book_count_label = ctk.CTkLabel(
            total_text_frame,
            text="0",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#7c6a9e"
        )
        self.book_count_label.pack(anchor="w")
        
        ctk.CTkLabel(
            total_text_frame,
            text="Total Books",
            font=ctk.CTkFont(size=11),
            text_color="#6a6680"
        ).pack(anchor="w")
        
        avail_card = ctk.CTkFrame(
            stats_row,
            fg_color="#f5f9f7",
            corner_radius=12,
            width=150,
            height=60,
            border_width=1,
            border_color="#c8e0d8"
        )
        avail_card.pack(side="left")
        avail_card.pack_propagate(False)
        
        avail_inner = ctk.CTkFrame(avail_card, fg_color="transparent")
        avail_inner.pack(fill="both", expand=True, padx=15, pady=8)
        
        ctk.CTkLabel(
            avail_inner,
            text="✅",
            font=ctk.CTkFont(size=18)
        ).pack(side="left", padx=(0, 8))
        
        avail_text_frame = ctk.CTkFrame(avail_inner, fg_color="transparent")
        avail_text_frame.pack(side="left")
        
        self.available_label = ctk.CTkLabel(
            avail_text_frame,
            text="0",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#6a9e8a"
        )
        self.available_label.pack(anchor="w")
        
        ctk.CTkLabel(
            avail_text_frame,
            text="Available",
            font=ctk.CTkFont(size=11),
            text_color="#6a6680"
        ).pack(anchor="w")
        
        shadow_frame = ctk.CTkFrame(
            header_frame, 
            fg_color="#e8e4ee",
            height=2
        )
        shadow_frame.grid(row=4, column=0, sticky="ew", padx=40)
        
        row += 1
        
        
        search_frame = ctk.CTkFrame(
            main_frame, 
            fg_color="#ffffff",
            corner_radius=14,
            border_width=1,
            border_color="#e8e4ee"
        )
        search_frame.grid(row=row, column=0, padx=45, pady=(25, 20), sticky="ew")
        search_frame.grid_columnconfigure(0, weight=1)
        row += 1
        
        self.search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="🔍 Search by title, author, or ISBN...",
            height=50,
            font=ctk.CTkFont(size=15),
            corner_radius=10,
            border_color="#dcd8e6",
            border_width=2,
            fg_color="#faf8fc",
            text_color="#2d2a3a",
            placeholder_text_color="#a09aac"
        )
        self.search_entry.grid(row=0, column=0, padx=(20, 10), pady=(16, 16), sticky="ew")
        self.search_entry.bind("<KeyRelease>", self.search_books)
        
        btn_frame = ctk.CTkFrame(search_frame, fg_color="transparent")
        btn_frame.grid(row=0, column=1, padx=10, pady=16, sticky="e")
        
        self.btn_add = ctk.CTkButton(
            btn_frame,
            text="➕ Add Book",
            command=self.add_book,
            height=50,
            width=150,
            font=ctk.CTkFont(size=15, weight="bold"),
            corner_radius=10,
            fg_color="#7c6a9e",
            hover_color="#5a4a7a",
            border_width=0
        )
        self.btn_add.grid(row=0, column=0, padx=5)
        
        self.btn_refresh = ctk.CTkButton(
            btn_frame,
            text="↻ Refresh",
            command=self.load_books,
            height=50,
            width=120,
            font=ctk.CTkFont(size=15),
            corner_radius=10,
            fg_color="#f0ecf5",
            hover_color="#e4dcee",
            text_color="#5a4a7a",
            border_width=1,
            border_color="#dcd8e6"
        )
        self.btn_refresh.grid(row=0, column=1, padx=5)
        
        
        table_frame = ctk.CTkFrame(
            main_frame, 
            fg_color="#ffffff",
            corner_radius=14,
            border_width=1,
            border_color="#e8e4ee"
        )
        table_frame.grid(row=row, column=0, padx=45, pady=10, sticky="nsew")
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)
        row += 1
        
        style = ttk.Style()
        style.theme_use("clam")
        
        style.configure("Treeview",
                       background="#ffffff",
                       foreground="#2d2a3a",
                       rowheight=46,
                       fieldbackground="#ffffff",
                       borderwidth=0,
                       relief="flat",
                       font=('Segoe UI', 12))
        
        style.configure("Treeview.Heading",
                       background="#f7f5f9",
                       foreground="#7c6a9e",
                       font=('Segoe UI', 13, 'bold'),
                       borderwidth=0,
                       relief="flat")
        
        style.map('Treeview',
                 background=[('selected', '#e8e0f0')],
                 foreground=[('selected', '#2d2a3a')])
        
        style.map('Treeview.Heading',
                 background=[('active', '#f0ecf5')])
        
        style.layout("Treeview", [('Treeview.treearea', {'sticky': 'nswe'})])
        
        columns = ("ID", "Title", "Author", "Year", "Copies", "Available")
        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=22
        )
        
        col_widths = {
            "ID": 60, 
            "Title": 380, 
            "Author": 280,
            "Year": 100, 
            "Copies": 100, 
            "Available": 100
        }
        
        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=col_widths.get(col, 100), anchor="w" if col in ["Title", "Author"] else "center")
        
        v_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        h_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=self.table.xview)
        self.table.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
        
        self.table.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)
        v_scroll.grid(row=0, column=1, sticky="ns")
        h_scroll.grid(row=1, column=0, sticky="ew")
        
        self.table.bind("<Double-1>", self.edit_selected)
        
        
        bottom_frame = ctk.CTkFrame(
            main_frame, 
            fg_color="#ffffff",
            corner_radius=14,
            border_width=1,
            border_color="#e8e4ee"
        )
        bottom_frame.grid(row=row, column=0, padx=45, pady=(10, 30), sticky="ew")
        bottom_frame.grid_columnconfigure(0, weight=1)
        row += 1
        
        status_container = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        status_container.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        status_dot = ctk.CTkLabel(
            status_container,
            text="●",
            font=ctk.CTkFont(size=14),
            text_color="#7c6a9e"
        )
        status_dot.pack(side="left", padx=(0, 8))
        
        self.status_label = ctk.CTkLabel(
            status_container,
            text="System ready",
            font=ctk.CTkFont(size=13),
            text_color="#6a6680"
        )
        self.status_label.pack(side="left")
        
        action_frame = ctk.CTkFrame(bottom_frame, fg_color="transparent")
        action_frame.grid(row=0, column=1, padx=10, pady=10, sticky="e")
        
        self.btn_edit = ctk.CTkButton(
            action_frame,
            text="✏️ Edit",
            command=self.edit_selected,
            height=40,
            width=90,
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=9,
            fg_color="#d4c4a0",
            hover_color="#c4b490",
            text_color="#ffffff",
            border_width=0
        )
        self.btn_edit.grid(row=0, column=0, padx=4)
        
        self.btn_delete = ctk.CTkButton(
            action_frame,
            text="🗑️ Delete",
            command=self.delete_selected,
            height=40,
            width=90,
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=9,
            fg_color="#c49a8a",
            hover_color="#b48a7a",
            text_color="#ffffff",
            border_width=0
        )
        self.btn_delete.grid(row=0, column=1, padx=4)
        
        self.btn_export = ctk.CTkButton(
            action_frame,
            text="📤 Export",
            command=self.export_csv,
            height=40,
            width=90,
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=9,
            fg_color="#6a9e8a",
            hover_color="#4a7a6a",
            text_color="#ffffff",
            border_width=0
        )
        self.btn_export.grid(row=0, column=2, padx=4)
        
        self.btn_stats = ctk.CTkButton(
            action_frame,
            text="📊 Stats",
            command=self.show_stats,
            height=40,
            width=90,
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=9,
            fg_color="#7c6a9e",
            hover_color="#5a4a7a",
            text_color="#ffffff",
            border_width=0
        )
        self.btn_stats.grid(row=0, column=3, padx=4)
    
    
    
    def load_books(self, search=""):
        for item in self.table.get_children():
            self.table.delete(item)
        books = self.db.get_all_books(search)
        for idx, book in enumerate(books):
            tag = 'even' if idx % 2 == 0 else 'odd'
            self.table.insert("", "end", values=(
                book['id'],
                book['title'][:50],
                book['author'][:40],
                book['year'] or '—',
                book['copies'],
                book['available_copies']
            ), tags=(tag,))
        
        self.table.tag_configure('even', background='#ffffff')
        self.table.tag_configure('odd', background='#f7f5f9')
        
        total = len(books)
        available = sum(b['available_copies'] for b in books)
        
        self.book_count_label.configure(text=str(total))
        self.available_label.configure(text=str(available))
        self.status_label.configure(text=f"● {total} books loaded")
    
    def search_books(self, event=None):
        search = self.search_entry.get().strip()
        self.load_books(search)
    
    def add_book(self):
        print("➕ Add Book button clicked")
        
        
        dialog = BookDialog(self)
        
        
        self.wait_window(dialog)
        
        
        print(f"📊 Dialog result after wait: {dialog.result}")
        
        if dialog.result:
            print("✅ Dialog returned True")
            data = dialog.get_data()
            print(f"📊 Data from dialog: {data}")
            
            if data:
                result = self.db.add_book(**data)
                print(f"💾 Database result: {result}")
                
                if result:
                    self.load_books()
                    self.status_label.configure(text="● Book added successfully ✓")
                    print("✅ Book added successfully!")
                else:
                    self.status_label.configure(text="● Error adding book!")
                    print("❌ Database add failed!")
            else:
                print("❌ No data from dialog!")
        else:
            print("❌ Dialog was cancelled or returned False")
    
    def edit_selected(self, event=None):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a book to edit.")
            return
        book_id = self.table.item(selected[0])['values'][0]
        book = self.db.get_book_by_id(book_id)
        dialog = BookDialog(self, book_data=book)
        self.wait_window(dialog)
        if dialog.result:
            data = dialog.get_data()
            self.db.update_book(book_id, **data)
            self.load_books()
            self.status_label.configure(text="● Book updated successfully ✓")
    
    def delete_selected(self):
        selected = self.table.selection()
        if not selected:
            messagebox.showwarning("No Selection", "Please select a book to delete.")
            return
        book_id = self.table.item(selected[0])['values'][0]
        title = self.table.item(selected[0])['values'][1]
        if messagebox.askyesno("Confirm Delete", f"Delete '{title}' permanently?"):
            success = self.db.delete_book(book_id)
            if success:
                self.load_books()
                self.status_label.configure(text="● Book deleted")
            else:
                messagebox.showerror("Error", "Cannot delete: Book is currently borrowed.")
    
    def export_csv(self):
        filename = f"library_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        books = self.db.get_all_books()
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Title', 'Author', 'Year', 'Copies', 'Available'])
            for book in books:
                writer.writerow([
                    book['id'],
                    book['title'],
                    book['author'],
                    book['year'] or '',
                    book['copies'],
                    book['available_copies']
                ])
        messagebox.showinfo("Export Complete", f"Exported {len(books)} books to:\n{filename}")
        self.status_label.configure(text=f"● {len(books)} books exported")
    
    def show_stats(self):
        books = self.db.get_all_books()
        total = len(books)
        total_copies = sum(b['copies'] for b in books)
        available = sum(b['available_copies'] for b in books)
        borrowed = total_copies - available
        
        stats_msg = (
            "📊 Library Statistics\n"
            "═══════════════════════\n\n"
            f"📚 Total Books: {total}\n"
            f"📖 Total Copies: {total_copies}\n"
            f"✅ Available: {available}\n"
            f"❌ Borrowed: {borrowed}\n\n"
            "═══════════════════════"
        )
        messagebox.showinfo("📊 Library Statistics", stats_msg)
    
    def on_closing(self):
        self.db.close()
        self.destroy()