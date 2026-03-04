import customtkinter as ctk
import json
import os
import secrets
import string

from crypto_utils import encrypt_password, decrypt_password
from database import load_vault, add_entry, update_entry, delete_entry
from auth import master_password_exists, create_master_password, verify_master_password

APP_WIDTH = 1100
APP_HEIGHT = 650
CONFIG_FILE = "config.json"

ctk.set_appearance_mode("dark")

class LoginWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("PhantomKey Login")
        self.geometry("400x300")

        ctk.CTkLabel(self, text="PhantomKey", font=("JetBrains Mono", 24)).pack(pady=20)

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Master Password", show="*")
        self.password_entry.pack(pady=10)

        ctk.CTkButton(self, text="Unlock Vault", command=self.login).pack(pady=10)

        self.status = ctk.CTkLabel(self, text="")
        self.status.pack()

    def login(self):

        password = self.password_entry.get()

        if verify_master_password(password):
            self.destroy()
            app = PhantomKey()
            app.mainloop()
        else:
            self.status.configure(text="Invalid password", text_color="red")


class SetupWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Setup PhantomKey")
        self.geometry("400x300")

        ctk.CTkLabel(self, text="Create Master Password", font=("JetBrains Mono", 20)).pack(pady=20)

        self.password_entry = ctk.CTkEntry(self, placeholder_text="Master Password", show="*")
        self.password_entry.pack(pady=10)

        self.confirm_entry = ctk.CTkEntry(self, placeholder_text="Confirm Password", show="*")
        self.confirm_entry.pack(pady=10)

        ctk.CTkButton(self, text="Create Vault", command=self.setup).pack(pady=10)

        self.status = ctk.CTkLabel(self, text="")
        self.status.pack()

    def setup(self):

        p1 = self.password_entry.get()
        p2 = self.confirm_entry.get()

        if p1 != p2:
            self.status.configure(text="Passwords do not match", text_color="red")
            return

        create_master_password(p1)

        self.destroy()
        app = PhantomKey()
        app.mainloop()


class PhantomKey(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("PhantomKey")
        self.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")

        self.selected_index = None

        self.load_theme()
        self.create_layout()

    # ---------------- THEME SYSTEM ----------------

    THEMES = {
        "Obsidian": {"button": "#2B2B2B"},
        "Venom": {"button": "#145A32"},
        "Midnight": {"button": "#1A237E"},
        "Crimson": {"button": "#7B1E1E"},
    }

    def load_theme(self):
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r") as f:
                config = json.load(f)
                self.current_theme = config.get("theme", "Obsidian")
        else:
            self.current_theme = "Obsidian"

    def save_theme(self, theme):
        with open(CONFIG_FILE, "w") as f:
            json.dump({"theme": theme}, f)

    def change_theme(self, choice):
        self.current_theme = choice
        self.save_theme(choice)
        self.refresh_ui()

    def refresh_ui(self):
        for widget in self.winfo_children():
            widget.destroy()
        self.create_layout()

    # ---------------- LAYOUT ----------------

    def create_layout(self):

        accent = self.THEMES[self.current_theme]["button"]

        self.sidebar = ctk.CTkFrame(self, width=220)
        self.sidebar.pack(side="left", fill="y")

        ctk.CTkLabel(
            self.sidebar,
            text="PhantomKey",
            font=("JetBrains Mono", 22)
        ).pack(pady=30)

        ctk.CTkButton(self.sidebar,
                      text="Generator",
                      fg_color=accent,
                      command=self.show_generator).pack(pady=10, padx=20)

        ctk.CTkButton(self.sidebar,
                      text="Vault",
                      fg_color=accent,
                      command=self.show_vault).pack(pady=10, padx=20)

        self.theme_menu = ctk.CTkOptionMenu(
            self.sidebar,
            values=list(self.THEMES.keys()),
            command=self.change_theme
        )
        self.theme_menu.set(self.current_theme)
        self.theme_menu.pack(pady=40)

        self.container = ctk.CTkFrame(self)
        self.container.pack(side="right", fill="both", expand=True)

        self.generator_frame = ctk.CTkFrame(self.container)
        self.vault_frame = ctk.CTkFrame(self.container)

        self.build_generator(accent)
        self.build_vault(accent)

        self.show_generator()

    # ---------------- GENERATOR PAGE ----------------

    def build_generator(self, accent):

        gen_card = ctk.CTkFrame(self.generator_frame)
        gen_card.pack(expand=True)

        ctk.CTkLabel(
            gen_card,
            text="Password Generator",
            font=("JetBrains Mono", 26)
        ).pack(pady=20)

        self.length_slider = ctk.CTkSlider(
            gen_card, from_=6, to=32, number_of_steps=26, width=300)
        self.length_slider.set(12)
        self.length_slider.pack(pady=10)

        self.length_label = ctk.CTkLabel(
            gen_card, text="Length: 12")
        self.length_label.pack()

        def update_length(value):
            self.length_label.configure(text=f"Length: {int(value)}")

        self.length_slider.configure(command=update_length)

        self.include_numbers = ctk.CTkCheckBox(
            gen_card, text="Include Numbers")
        self.include_numbers.select()
        self.include_numbers.pack(pady=5)

        self.include_symbols = ctk.CTkCheckBox(
            gen_card, text="Include Symbols")
        self.include_symbols.select()
        self.include_symbols.pack(pady=5)

        output_frame = ctk.CTkFrame(gen_card, fg_color="transparent")
        output_frame.pack(pady=20)

        self.password_output = ctk.CTkEntry(
            output_frame, width=350)
        self.password_output.pack(side="left", padx=5)

        ctk.CTkButton(
            output_frame,
            text="Copy",
            width=80,
            fg_color=accent,
            command=self.copy_password
        ).pack(side="left")

        ctk.CTkButton(
            gen_card,
            text="Generate",
            width=200,
            fg_color=accent,
            command=self.generate_password
        ).pack(pady=15)

    def generate_password(self):

        length = int(self.length_slider.get())
        characters = string.ascii_letters

        if self.include_numbers.get():
            characters += string.digits

        if self.include_symbols.get():
            characters += string.punctuation

        password = "".join(secrets.choice(characters)
                           for _ in range(length))

        self.password_output.delete(0, "end")
        self.password_output.insert(0, password)

    def copy_password(self):
        password = self.password_output.get()
        if password:
            self.clipboard_clear()
            self.clipboard_append(password)

    # ---------------- VAULT PAGE ----------------

    def build_vault(self, accent):

        top_frame = ctk.CTkFrame(self.vault_frame)
        top_frame.pack(pady=20)

        self.website_entry = ctk.CTkEntry(
            top_frame, placeholder_text="Website", width=200)
        self.website_entry.pack(side="left", padx=5)

        self.password_entry = ctk.CTkEntry(
            top_frame, placeholder_text="Password", width=200)
        self.password_entry.pack(side="left", padx=5)

        ctk.CTkButton(
            top_frame,
            text="Save",
            width=100,
            fg_color=accent,
            command=self.save_vault_entry
        ).pack(side="left", padx=5)

        self.vault_display = ctk.CTkScrollableFrame(
            self.vault_frame, width=750, height=420)
        self.vault_display.pack(pady=20)

    def save_vault_entry(self):

        website = self.website_entry.get()
        password = self.password_entry.get()

        if not website or not password:
            return

        encrypted = encrypt_password(password)

        if self.selected_index is None:
            add_entry(website, encrypted)
        else:
            update_entry(self.selected_index, website, encrypted)
            self.selected_index = None

        self.website_entry.delete(0, "end")
        self.password_entry.delete(0, "end")

        self.load_vault_entries()

    def load_vault_entries(self):

        for widget in self.vault_display.winfo_children():
            widget.destroy()

        data = load_vault()

        for index, entry in enumerate(data):

            decrypted = decrypt_password(entry["password"])

            row = ctk.CTkFrame(self.vault_display)
            row.pack(fill="x", pady=5, padx=5)

            ctk.CTkLabel(
                row,
                text=f"{entry['website']} → {decrypted}",
                anchor="w"
            ).pack(side="left", padx=10)

            ctk.CTkButton(
                row,
                text="Copy",
                width=60,
                command=lambda p=decrypted: self.copy_row(p)
            ).pack(side="right", padx=3)

            ctk.CTkButton(
                row,
                text="Delete",
                width=60,
                fg_color="red",
                command=lambda i=index: self.delete_entry_ui(i)
            ).pack(side="right", padx=3)

            ctk.CTkButton(
                row,
                text="Edit",
                width=60,
                command=lambda i=index: self.edit_entry(i)
            ).pack(side="right", padx=3)

    def copy_row(self, password):
        self.clipboard_clear()
        self.clipboard_append(password)

    def edit_entry(self, index):

        data = load_vault()
        entry = data[index]

        decrypted = decrypt_password(entry["password"])

        self.website_entry.delete(0, "end")
        self.website_entry.insert(0, entry["website"])

        self.password_entry.delete(0, "end")
        self.password_entry.insert(0, decrypted)

        self.selected_index = index

    def delete_entry_ui(self, index):
        delete_entry(index)
        self.load_vault_entries()

    # ---------------- PAGE SWITCH ----------------

    def show_generator(self):
        self.vault_frame.pack_forget()
        self.generator_frame.pack(fill="both", expand=True)

    def show_vault(self):
        self.generator_frame.pack_forget()
        self.vault_frame.pack(fill="both", expand=True)
        self.load_vault_entries()


if __name__ == "__main__":

    if master_password_exists():
        login = LoginWindow()
        login.mainloop()
    else:
        setup = SetupWindow()
        setup.mainloop()
