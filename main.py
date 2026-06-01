import customtkinter as ctk
import json
import os
import secrets
import string

from crypto_utils import encrypt_password, decrypt_password, initialize_cipher
from database import load_vault, add_entry, update_entry, delete_entry
from auth import (
    master_password_exists,
    create_master_password,
    verify_master_password,
    get_encryption_key
)

APP_WIDTH = 1400
APP_HEIGHT = 800
CONFIG_FILE = "config.json"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ==================== COLOR SCHEME ====================
COLORS = {
    "bg_primary": "#0f0f0f",
    "bg_secondary": "#1a1a1a",
    "bg_tertiary": "#252525",
    "accent": "#00d084",
    "accent_dark": "#00a866",
    "text_primary": "#ffffff",
    "text_secondary": "#b0b0b0",
    "error": "#ff6b6b",
    "success": "#00d084",
    "warning": "#ffa500",
}

class ModernEntry(ctk.CTkEntry):
    """Enhanced entry widget with better styling"""
    def __init__(self, parent, **kwargs):
        kwargs.setdefault('height', 40)
        kwargs.setdefault('border_width', 1)
        kwargs.setdefault('border_color', COLORS["bg_tertiary"])
        kwargs.setdefault('text_color', COLORS["text_primary"])
        kwargs.setdefault('placeholder_text_color', COLORS["text_secondary"])
        
        super().__init__(
            parent,
            fg_color=COLORS["bg_secondary"],
            **kwargs
        )

class ModernButton(ctk.CTkButton):
    """Enhanced button widget with consistent styling"""
    def __init__(self, parent, **kwargs):
        kwargs.setdefault('height', 40)
        kwargs.setdefault('border_width', 0)
        kwargs.setdefault('corner_radius', 8)
        kwargs.setdefault('font', ("Segoe UI", 12, "bold"))
        
        super().__init__(parent, **kwargs)

class LoginWindow(ctk.CTk):
    """Modern login window with improved UX"""

    def __init__(self):
        super().__init__()
        self.title("PhantomKey Login")
        self.geometry("600x750")
        self.resizable(False, False)
        
        # Center window
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")
        
        self.configure(fg_color=COLORS["bg_primary"])
        self.build_ui()

    def build_ui(self):
        """Build the login UI"""
        # Header container
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(pady=80, padx=20, fill="both", expand=True)

        # Logo with icon
        logo_frame = ctk.CTkFrame(header, fg_color="transparent")
        logo_frame.pack(pady=20)

        ctk.CTkLabel(
            logo_frame,
            text="◈",
            font=("Arial", 56, "bold"),
            text_color=COLORS["accent"]
        ).pack()

        ctk.CTkLabel(
            logo_frame,
            text="PhantomKey",
            font=("Segoe UI", 36, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=15)

        ctk.CTkLabel(
            logo_frame,
            text="Secure Password Manager",
            font=("Segoe UI", 13),
            text_color=COLORS["text_secondary"]
        ).pack()

        # Input container
        input_container = ctk.CTkFrame(self, fg_color=COLORS["bg_secondary"], corner_radius=16)
        input_container.pack(pady=40, padx=40, fill="both", expand=True)

        ctk.CTkLabel(
            input_container,
            text="Master Password",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(30, 15), padx=30)

        self.password_entry = ModernEntry(
            input_container,
            placeholder_text="Enter your master password",
            show="●",
            width=250
        )
        self.password_entry.pack(pady=15, padx=30, fill="x")
        self.password_entry.bind("<Return>", lambda e: self.login())

        # Status label
        self.status = ctk.CTkLabel(
            input_container,
            text="",
            font=("Segoe UI", 12),
            text_color=COLORS["error"]
        )
        self.status.pack(pady=15)

        # Button container
        button_container = ctk.CTkFrame(input_container, fg_color="transparent")
        button_container.pack(pady=(15, 30), padx=30, fill="x", expand=True)

        unlock_btn = ModernButton(
            button_container,
            text="🔓 Unlock Vault",
            height=45,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_dark"],
            text_color="#000000",
            font=("Segoe UI", 13, "bold"),
            command=self.login
        )
        unlock_btn.pack(fill="x")

        # Footer
        footer = ctk.CTkLabel(
            self,
            text="Encrypted • Secure • Fast",
            font=("Segoe UI", 11),
            text_color=COLORS["text_secondary"]
        )
        footer.pack(side="bottom", pady=25)

    def login(self):
        """Verify master password and open vault"""
        password = self.password_entry.get()

        if not password:
            self.status.configure(text="Please enter your password")
            return

        if verify_master_password(password):
            try:
                key = get_encryption_key(password)
                initialize_cipher(key)
                self.destroy()
                app = PhantomKey()
                app.mainloop()
            except Exception as e:
                self.status.configure(text=f"Error: {str(e)}")
        else:
            self.status.configure(text="Invalid password. Try again.")
            self.password_entry.delete(0, "end")


class SetupWindow(ctk.CTk):
    """Modern setup window with improved UX"""

    def __init__(self):
        super().__init__()
        self.title("PhantomKey Setup")
        self.geometry("600x900")
        self.resizable(False, False)

        # Center window
        self.update_idletasks()
        width = self.winfo_width()
        height = self.winfo_height()
        x = (self.winfo_screenwidth() // 2) - (width // 2)
        y = (self.winfo_screenheight() // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        self.configure(fg_color=COLORS["bg_primary"])
        self.build_ui()

    def build_ui(self):
        """Build the setup UI"""
        # Main scrollable container
        main_frame = ctk.CTkScrollableFrame(self, fg_color=COLORS["bg_primary"])
        main_frame.pack(fill="both", expand=True, padx=0, pady=0)

        # Header
        header = ctk.CTkFrame(main_frame, fg_color="transparent")
        header.pack(pady=50, padx=20)

        ctk.CTkLabel(
            header,
            text="◈",
            font=("Arial", 56, "bold"),
            text_color=COLORS["accent"]
        ).pack()

        ctk.CTkLabel(
            header,
            text="Create Master Password",
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=20)

        ctk.CTkLabel(
            header,
            text="This password will secure all your data",
            font=("Segoe UI", 12),
            text_color=COLORS["text_secondary"]
        ).pack()

        # Input container
        input_container = ctk.CTkFrame(main_frame, fg_color=COLORS["bg_secondary"], corner_radius=16)
        input_container.pack(pady=30, padx=40, fill="x")

        # Password field
        ctk.CTkLabel(
            input_container,
            text="Master Password",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(25, 12), padx=25)

        self.password_entry = ModernEntry(
            input_container,
            placeholder_text="Create a strong password",
            show="●",
            width=250
        )
        self.password_entry.pack(pady=10, padx=25, fill="x")
        self.password_entry.bind("<KeyRelease>", self.check_strength)

        # Confirm password field
        ctk.CTkLabel(
            input_container,
            text="Confirm Password",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(20, 12), padx=25)

        self.confirm_entry = ModernEntry(
            input_container,
            placeholder_text="Confirm your password",
            show="●",
            width=250
        )
        self.confirm_entry.pack(pady=10, padx=25, fill="x")
        self.confirm_entry.bind("<Return>", lambda e: self.setup())

        # Password strength indicator
        self.strength_label = ctk.CTkLabel(
            input_container,
            text="Password strength: Weak",
            font=("Segoe UI", 11),
            text_color=COLORS["warning"]
        )
        self.strength_label.pack(pady=15, padx=25)

        # Status label
        self.status = ctk.CTkLabel(
            input_container,
            text="",
            font=("Segoe UI", 12),
            text_color=COLORS["error"]
        )
        self.status.pack(pady=10, padx=25)

        # Button container
        button_container = ctk.CTkFrame(input_container, fg_color="transparent")
        button_container.pack(pady=(15, 25), padx=25, fill="x")

        create_btn = ModernButton(
            button_container,
            text="🔐 Create Vault",
            height=45,
            fg_color=COLORS["accent"],
            hover_color=COLORS["accent_dark"],
            text_color="#000000",
            font=("Segoe UI", 13, "bold"),
            command=self.setup
        )
        create_btn.pack(fill="x")

    def check_strength(self, event=None):
        """Check password strength"""
        password = self.password_entry.get()
        
        if len(password) < 6:
            strength = "Weak"
            color = COLORS["error"]
        elif len(password) < 10:
            strength = "Fair"
            color = COLORS["warning"]
        elif len(password) < 14:
            strength = "Good"
            color = COLORS["success"]
        else:
            strength = "Strong"
            color = COLORS["success"]
        
        self.strength_label.configure(
            text=f"Password strength: {strength}",
            text_color=color
        )

    def setup(self):
        """Create master password"""
        p1 = self.password_entry.get()
        p2 = self.confirm_entry.get()

        if not p1 or not p2:
            self.status.configure(text="Please fill in all fields")
            return

        if len(p1) < 6:
            self.status.configure(text="Password must be at least 6 characters")
            return

        if p1 != p2:
            self.status.configure(text="Passwords do not match")
            return

        try:
            create_master_password(p1)
            key = get_encryption_key(p1)
            initialize_cipher(key)
            self.destroy()
            app = PhantomKey()
            app.mainloop()
        except Exception as e:
            self.status.configure(text=f"Error: {str(e)}")


class PhantomKey(ctk.CTk):
    """Modern password manager main window"""

    def __init__(self):
        super().__init__()
        self.title("PhantomKey - Password Manager")
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.minsize(1200, 700)
        
        self.configure(fg_color=COLORS["bg_primary"])

        self.selected_index = None
        self.current_page = "vault"
        self.show_passwords = {}  # Track password visibility per entry
        
        # Initialize frames first
        self.vault_frame = None
        self.generator_frame = None
        self.vault_display = None

        self.load_theme()
        self.create_layout()

    # ==================== THEME SYSTEM ====================

    THEMES = {
        "Venom": {"accent": "#00d084", "accent_dark": "#00a866"},
        "Obsidian": {"accent": "#7c3aed", "accent_dark": "#6d28d9"},
        "Midnight": {"accent": "#3b82f6", "accent_dark": "#1d4ed8"},
        "Crimson": {"accent": "#ef4444", "accent_dark": "#dc2626"},
    }

    def load_theme(self):
        if os.path.exists(CONFIG_FILE):
            try:
                with open(CONFIG_FILE, "r") as f:
                    config = json.load(f)
                    self.current_theme = config.get("theme", "Venom")
            except:
                self.current_theme = "Venom"
        else:
            self.current_theme = "Venom"

    def save_theme(self, theme):
        with open(CONFIG_FILE, "w") as f:
            json.dump({"theme": theme}, f)

    def change_theme(self, choice):
        if choice == self.current_theme:
            return
        self.current_theme = choice
        self.save_theme(choice)
        self.refresh_ui()

    def refresh_ui(self):
        """Refresh UI"""
        if hasattr(self, 'sidebar') and self.sidebar:
            self.sidebar.destroy()
        self.create_sidebar()

    def get_accent_color(self):
        return self.THEMES.get(self.current_theme, self.THEMES["Venom"])["accent"]

    def get_accent_dark_color(self):
        return self.THEMES.get(self.current_theme, self.THEMES["Venom"])["accent_dark"]

    # ==================== LAYOUT ====================

    def create_layout(self):
        """Create the main layout"""
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.create_sidebar()

        # Content area
        self.content_frame = ctk.CTkFrame(
            self,
            fg_color=COLORS["bg_primary"],
            corner_radius=0
        )
        self.content_frame.grid(row=0, column=1, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

        # Build pages
        self.vault_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["bg_primary"])
        self.generator_frame = ctk.CTkFrame(self.content_frame, fg_color=COLORS["bg_primary"])

        accent = self.get_accent_color()
        self.build_generator(accent)
        self.build_vault(accent)

        self.show_vault()

    def create_sidebar(self):
        """Create the sidebar"""
        self.sidebar = ctk.CTkFrame(
            self,
            width=80,
            fg_color=COLORS["bg_secondary"],
            corner_radius=0
        )
        self.sidebar.grid(row=0, column=0, sticky="ns", padx=0, pady=0)
        self.sidebar.grid_propagate(False)

        # Logo
        logo_container = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        logo_container.pack(pady=35)

        ctk.CTkLabel(
            logo_container,
            text="◈",
            font=("Arial", 36, "bold"),
            text_color=self.get_accent_color()
        ).pack()

        ctk.CTkLabel(
            logo_container,
            text="PK",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(pady=(5, 0))

        # Spacer
        ctk.CTkFrame(self.sidebar, fg_color="transparent").pack(pady=10)

        # Nav buttons
        button_frame = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        button_frame.pack(pady=20, padx=10)

        self.vault_btn = ctk.CTkButton(
            button_frame,
            text="🗂",
            width=60,
            height=60,
            corner_radius=12,
            fg_color=COLORS["bg_tertiary"],
            hover_color=self.get_accent_color(),
            text_color=COLORS["text_primary"],
            font=("Arial", 24),
            command=self.show_vault,
            border_width=2,
            border_color=COLORS["bg_tertiary"]
        )
        self.vault_btn.pack(pady=12)

        self.generator_btn = ctk.CTkButton(
            button_frame,
            text="⚡",
            width=60,
            height=60,
            corner_radius=12,
            fg_color=COLORS["bg_tertiary"],
            hover_color=self.get_accent_color(),
            text_color=COLORS["text_primary"],
            font=("Arial", 24),
            command=self.show_generator,
            border_width=2,
            border_color=COLORS["bg_tertiary"]
        )
        self.generator_btn.pack(pady=12)

        # Spacer
        spacer = ctk.CTkFrame(self.sidebar, fg_color="transparent")
        spacer.pack(fill="both", expand=True)

        # Theme menu
        theme_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=list(self.THEMES.keys()),
            command=self.change_theme,
            width=60,
            height=40,
            fg_color=COLORS["bg_tertiary"],
            button_color=self.get_accent_color(),
            text_color=COLORS["text_primary"],
            dropdown_fg_color=COLORS["bg_secondary"],
            dropdown_hover_color=self.get_accent_color(),
            dropdown_text_color=COLORS["text_primary"]
        )
        theme_menu.set(self.current_theme)
        theme_menu.pack(side="bottom", pady=20, padx=10)

    # ==================== GENERATOR PAGE ====================

    def build_generator(self, accent):
        """Build password generator UI"""
        main_container = ctk.CTkFrame(self.generator_frame, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=50, pady=50)

        # Header
        header = ctk.CTkFrame(main_container, fg_color="transparent")
        header.pack(fill="x", pady=(0, 40))

        ctk.CTkLabel(
            header,
            text="⚡ Password Generator",
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Generate strong, random passwords instantly",
            font=("Segoe UI", 12),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", pady=(8, 0))

        # Generator card
        card = ctk.CTkFrame(main_container, fg_color=COLORS["bg_secondary"], corner_radius=16)
        card.pack(fill="both", expand=True)

        content = ctk.CTkFrame(card, fg_color="transparent")
        content.pack(fill="both", expand=True, padx=40, pady=40)

        # Length slider
        slider_frame = ctk.CTkFrame(content, fg_color="transparent")
        slider_frame.pack(fill="x", pady=30)

        ctk.CTkLabel(
            slider_frame,
            text="Password Length",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w", pady=(0, 15))

        slider_container = ctk.CTkFrame(slider_frame, fg_color="transparent")
        slider_container.pack(fill="x")

        self.length_slider = ctk.CTkSlider(
            slider_container,
            from_=6,
            to=32,
            number_of_steps=26,
            fg_color=COLORS["bg_tertiary"],
            progress_color=accent,
            button_color=accent,
            height=8
        )
        self.length_slider.set(16)
        self.length_slider.pack(side="left", fill="x", expand=True, padx=(0, 25))

        self.length_label = ctk.CTkLabel(
            slider_container,
            text="16",
            font=("Segoe UI", 14, "bold"),
            text_color=accent,
            width=40
        )
        self.length_label.pack(side="left")

        self.length_slider.configure(command=self.update_length)

        # Options
        options_frame = ctk.CTkFrame(content, fg_color="transparent")
        options_frame.pack(fill="x", pady=30)

        ctk.CTkLabel(
            options_frame,
            text="Options",
            font=("Segoe UI", 13, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w", pady=(0, 15))

        self.include_numbers = ctk.CTkCheckBox(
            options_frame,
            text="Include Numbers (0-9)",
            font=("Segoe UI", 12),
            text_color=COLORS["text_primary"],
            checkmark_color=accent,
            border_color=COLORS["bg_tertiary"],
            fg_color=accent
        )
        self.include_numbers.select()
        self.include_numbers.pack(anchor="w", pady=8)

        self.include_symbols = ctk.CTkCheckBox(
            options_frame,
            text="Include Symbols (!@#$%^&*)",
            font=("Segoe UI", 12),
            text_color=COLORS["text_primary"],
            checkmark_color=accent,
            border_color=COLORS["bg_tertiary"],
            fg_color=accent
        )
        self.include_symbols.select()
        self.include_symbols.pack(anchor="w", pady=8)

        # Output section
        output_frame = ctk.CTkFrame(content, fg_color=COLORS["bg_tertiary"], corner_radius=12)
        output_frame.pack(fill="x", pady=40)

        ctk.CTkLabel(
            output_frame,
            text="Generated Password",
            font=("Segoe UI", 12, "bold"),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", padx=20, pady=(15, 10))

        output_container = ctk.CTkFrame(output_frame, fg_color="transparent")
        output_container.pack(fill="x", padx=20, pady=(0, 20))

        self.password_output = ModernEntry(
            output_container,
            width=300
        )
        self.password_output.pack(side="left", fill="both", expand=True, padx=(0, 15))

        copy_btn = ModernButton(
            output_container,
            text="📋 Copy",
            width=100,
            height=40,
            fg_color=accent,
            hover_color=self.get_accent_dark_color(),
            text_color="#000000",
            command=self.copy_password
        )
        copy_btn.pack(side="left")

        # Generate button
        button_frame = ctk.CTkFrame(content, fg_color="transparent")
        button_frame.pack(fill="x", pady=(20, 0))

        gen_btn = ModernButton(
            button_frame,
            text="🔄 Generate Password",
            height=50,
            fg_color=accent,
            hover_color=self.get_accent_dark_color(),
            text_color="#000000",
            font=("Segoe UI", 14, "bold"),
            command=self.generate_password
        )
        gen_btn.pack(fill="x")

    def update_length(self, value):
        self.length_label.configure(text=str(int(float(value))))

    def generate_password(self):
        length = int(self.length_slider.get())
        characters = string.ascii_letters

        if self.include_numbers.get():
            characters += string.digits

        if self.include_symbols.get():
            characters += string.punctuation

        password = "".join(secrets.choice(characters) for _ in range(length))

        self.password_output.delete(0, "end")
        self.password_output.insert(0, password)

    def copy_password(self):
        password = self.password_output.get()
        if password:
            self.clipboard_clear()
            self.clipboard_append(password)
            self.show_toast("✓ Password copied!")

    # ==================== VAULT PAGE ====================

    def build_vault(self, accent):
        """Build vault UI"""
        main_container = ctk.CTkFrame(self.vault_frame, fg_color="transparent")
        main_container.pack(fill="both", expand=True, padx=50, pady=50)

        # Header
        header = ctk.CTkFrame(main_container, fg_color="transparent")
        header.pack(fill="x", pady=(0, 30))

        ctk.CTkLabel(
            header,
            text="🗂 Password Vault",
            font=("Segoe UI", 32, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w")

        ctk.CTkLabel(
            header,
            text="Manage and organize all your passwords securely",
            font=("Segoe UI", 12),
            text_color=COLORS["text_secondary"]
        ).pack(anchor="w", pady=(8, 0))

        # Input card
        input_card = ctk.CTkFrame(main_container, fg_color=COLORS["bg_secondary"], corner_radius=16)
        input_card.pack(fill="x", pady=(0, 30))

        input_content = ctk.CTkFrame(input_card, fg_color="transparent")
        input_content.pack(fill="both", padx=25, pady=25)

        # Website and password row
        input_row1 = ctk.CTkFrame(input_content, fg_color="transparent")
        input_row1.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            input_row1,
            text="Website",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["text_secondary"]
        ).pack(side="left", padx=(0, 12))

        self.website_entry = ModernEntry(
            input_row1,
            placeholder_text="e.g., github.com",
            width=220
        )
        self.website_entry.pack(side="left", padx=8, fill="x", expand=True)

        # Second row - password and button
        input_row2 = ctk.CTkFrame(input_content, fg_color="transparent")
        input_row2.pack(fill="x")

        ctk.CTkLabel(
            input_row2,
            text="Password",
            font=("Segoe UI", 11, "bold"),
            text_color=COLORS["text_secondary"]
        ).pack(side="left", padx=(0, 12))

        self.password_entry = ModernEntry(
            input_row2,
            placeholder_text="Enter password",
            show="●",
            width=220
        )
        self.password_entry.pack(side="left", padx=8, fill="x", expand=True)

        save_btn = ModernButton(
            input_row2,
            text="💾 Save",
            width=120,
            fg_color=accent,
            hover_color=self.get_accent_dark_color(),
            text_color="#000000",
            command=self.save_vault_entry
        )
        save_btn.pack(side="left", padx=(20, 0))

        # Vault list header
        list_header = ctk.CTkFrame(main_container, fg_color="transparent")
        list_header.pack(fill="x", pady=(0, 15))

        ctk.CTkLabel(
            list_header,
            text="Your Passwords",
            font=("Segoe UI", 14, "bold"),
            text_color=COLORS["text_primary"]
        ).pack(anchor="w")

        # Scrollable vault display
        self.vault_display = ctk.CTkScrollableFrame(
            main_container,
            fg_color=COLORS["bg_secondary"],
            corner_radius=16
        )
        self.vault_display.pack(fill="both", expand=True)
        self.vault_display.grid_columnconfigure(0, weight=1)

        self.load_vault_entries()

    def save_vault_entry(self):
        website = self.website_entry.get().strip()
        password = self.password_entry.get()

        if not website or not password:
            self.show_toast("Please fill in all fields", "error")
            return

        try:
            encrypted = encrypt_password(password)

            if self.selected_index is None:
                add_entry(website, encrypted)
            else:
                update_entry(self.selected_index, website, encrypted)
                self.selected_index = None

            self.website_entry.delete(0, "end")
            self.password_entry.delete(0, "end")
            self.load_vault_entries()
            self.show_toast("✓ Password saved successfully!")
        except Exception as e:
            self.show_toast(f"Error: {str(e)}", "error")

    def load_vault_entries(self):
        """Load and display vault entries"""
        if not self.vault_display:
            return
            
        for widget in self.vault_display.winfo_children():
            widget.destroy()

        data = load_vault()

        if not data:
            empty_state = ctk.CTkFrame(self.vault_display, fg_color="transparent")
            empty_state.pack(expand=True, pady=80)

            ctk.CTkLabel(
                empty_state,
                text="🔐",
                font=("Arial", 64),
            ).pack(pady=15)

            ctk.CTkLabel(
                empty_state,
                text="No passwords saved yet",
                font=("Segoe UI", 16, "bold"),
                text_color=COLORS["text_primary"]
            ).pack()

            ctk.CTkLabel(
                empty_state,
                text="Add your first password to get started",
                font=("Segoe UI", 12),
                text_color=COLORS["text_secondary"]
            ).pack(pady=(10, 0))
            return

        for index, entry in enumerate(data):
            try:
                decrypted = decrypt_password(entry["password"])
            except Exception as e:
                decrypted = "[Error decrypting]"
            
            accent = self.get_accent_color()
            
            # Initialize visibility state for this entry
            if index not in self.show_passwords:
                self.show_passwords[index] = False

            row = ctk.CTkFrame(
                self.vault_display,
                fg_color=COLORS["bg_tertiary"],
                corner_radius=12
            )
            row.pack(fill="x", pady=10, padx=15)

            # Content
            content_frame = ctk.CTkFrame(row, fg_color="transparent")
            content_frame.pack(fill="both", expand=True, padx=20, pady=16)

            # Left side - info
            info_frame = ctk.CTkFrame(content_frame, fg_color="transparent")
            info_frame.pack(side="left", fill="both", expand=True)

            ctk.CTkLabel(
                info_frame,
                text=entry['website'],
                font=("Segoe UI", 13, "bold"),
                text_color=COLORS["text_primary"]
            ).pack(anchor="w")

            # Password display frame
            password_display_frame = ctk.CTkFrame(info_frame, fg_color="transparent")
            password_display_frame.pack(anchor="w", pady=(5, 0))

            def get_password_display(idx, pwd):
                if self.show_passwords.get(idx, False):
                    return pwd if pwd != "[Error decrypting]" else pwd
                else:
                    return f"{'●' * len(pwd)}" if pwd != "[Error decrypting]" else pwd

            password_label = ctk.CTkLabel(
                password_display_frame,
                text=get_password_display(index, decrypted),
                font=("Segoe UI", 11),
                text_color=COLORS["text_secondary"]
            )
            password_label.pack(side="left", padx=(0, 10))

            # Right side - buttons
            button_row = ctk.CTkFrame(content_frame, fg_color="transparent")
            button_row.pack(side="right", padx=(20, 0))

            # Toggle visibility button
            def create_toggle(idx, pwd_label, pwd):
                def toggle():
                    self.show_passwords[idx] = not self.show_passwords.get(idx, False)
                    pwd_label.configure(
                        text=get_password_display(idx, pwd)
                    )
                return toggle

            toggle_btn = ModernButton(
                button_row,
                text="👁️" if not self.show_passwords[index] else "👁️‍🗨️",
                width=45,
                height=40,
                fg_color=accent,
                hover_color=self.get_accent_dark_color(),
                text_color="#000000",
                font=("Segoe UI", 13),
                command=create_toggle(index, password_label, decrypted)
            )
            toggle_btn.pack(side="left", padx=5)

            copy_btn = ModernButton(
                button_row,
                text="📋",
                width=45,
                height=40,
                fg_color=accent,
                hover_color=self.get_accent_dark_color(),
                text_color="#000000",
                font=("Segoe UI", 13),
                command=lambda p=decrypted: self.copy_row(p)
            )
            copy_btn.pack(side="left", padx=5)

            edit_btn = ModernButton(
                button_row,
                text="✏️",
                width=45,
                height=40,
                fg_color=COLORS["bg_primary"],
                hover_color=COLORS["bg_tertiary"],
                text_color=COLORS["text_primary"],
                border_width=1,
                border_color=COLORS["bg_tertiary"],
                font=("Segoe UI", 13),
                command=lambda i=index: self.edit_entry(i)
            )
            edit_btn.pack(side="left", padx=5)

            delete_btn = ModernButton(
                button_row,
                text="🗑️",
                width=45,
                height=40,
                fg_color=COLORS["error"],
                hover_color="#cc5555",
                text_color="#ffffff",
                font=("Segoe UI", 13),
                command=lambda i=index: self.delete_entry_ui(i)
            )
            delete_btn.pack(side="left", padx=5)

    def copy_row(self, password):
        if password != "[Error decrypting]":
            self.clipboard_clear()
            self.clipboard_append(password)
            self.show_toast("✓ Password copied!")
        else:
            self.show_toast("Cannot copy: decryption failed", "error")

    def edit_entry(self, index):
        data = load_vault()
        entry = data[index]
        try:
            decrypted = decrypt_password(entry["password"])
        except:
            self.show_toast("Error decrypting password", "error")
            return

        self.website_entry.delete(0, "end")
        self.website_entry.insert(0, entry["website"])

        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, decrypted)

        self.selected_index = index
        self.show_toast("✓ Editing password - modify and save")

    def delete_entry_ui(self, index):
        delete_entry(index)
        self.show_passwords.pop(index, None)
        self.load_vault_entries()
        self.show_toast("✓ Password deleted", "error")

    # ==================== PAGE NAVIGATION ====================

    def show_generator(self):
        self.current_page = "generator"
        self.vault_frame.pack_forget()
        self.generator_frame.pack(fill="both", expand=True)

    def show_vault(self):
        self.current_page = "vault"
        self.generator_frame.pack_forget()
        self.vault_frame.pack(fill="both", expand=True)
        self.load_vault_entries()

    # ==================== UTILITIES ====================

    def show_toast(self, message, message_type="success"):
        """Show a toast notification"""
        toast = ctk.CTkToplevel(self)
        toast.geometry("350x70")
        toast.configure(fg_color=COLORS["bg_secondary"])
        toast.attributes("-topmost", True)
        toast.attributes("-alpha", 0.95)
        toast.resizable(False, False)
        
        # Position at bottom-right
        self.update_idletasks()
        x = self.winfo_x() + self.winfo_width() - 380
        y = self.winfo_y() + self.winfo_height() - 120
        toast.geometry(f"+{x}+{y}")

        color = COLORS["success"] if message_type == "success" else COLORS["error"]

        ctk.CTkLabel(
            toast,
            text=message,
            font=("Segoe UI", 12),
            text_color=COLORS["text_primary"]
        ).pack(expand=True)

        # Auto close after 2 seconds
        toast.after(2000, toast.destroy)


if __name__ == "__main__":
    if master_password_exists():
        login = LoginWindow()
        login.mainloop()
    else:
        setup = SetupWindow()
        setup.mainloop()
