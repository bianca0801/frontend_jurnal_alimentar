import customtkinter as ctk
import tkinter.messagebox as mb
from tkinter import DoubleVar
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import ttk
from tkinter import messagebox
from PIL import Image

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class MainApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Calorie's Mouse")
        self.geometry("800x700")

        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True)

        self.container.grid_rowconfigure(0, weight=1)
        self.container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (FirstFrame, Reg_1Frame, Reg_2Frame, Reg_3Frame,LoginFrame,JurnalFrame):
            frame = F(self.container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(FirstFrame)

    def show_frame(self, frame_class):
        frame = self.frames[frame_class]
        frame.tkraise()

class FirstFrame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(3, weight=1)

        title_image_frame = ctk.CTkFrame(self, fg_color="transparent")  # Fundal transparent
        title_image_frame.grid(row=0, column=0, columnspan=2, pady=(20, 10))
        title_image_frame.grid_columnconfigure(0, weight=0)
        title_image_frame.grid_columnconfigure(1, weight=1)

        image_path = r"C:\Users\dumit\Downloads\openart-5b244b78-da94-42f0-92f2-587ef0805e71.png"
        image = Image.open(image_path)  # Încarcă imaginea folosind PIL
        ctk_image = ctk.CTkImage(image, size=(200, 200))  # Creează un CTkImage (dimensiune mai mare)
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=0, column=0, padx=(10, 10))


        title_label = ctk.CTkLabel(
            title_image_frame,
            text="Calorie's Mouse",
            font=("Arial", 24, "bold"),
            fg_color="transparent"
        )
        title_label.grid(row=0, column=1, padx=(10, 10))


        next_button1 = ctk.CTkButton(
            self,
            text="Register",
            fg_color="#4CAF50",
            hover_color="#45A049",
            width=150,
            height=40,
            font=("Arial",16),
            command=lambda: controller.show_frame(Reg_1Frame)
        )
        next_button1.grid(row=1, column=0, padx=10, pady=(10, 5))

        next_button2 = ctk.CTkButton(
            self,
            text="Login",
            fg_color="#4CAF50",
            hover_color="#45A049",
            width=150,
            height=40,
            font = ("Arial", 16),
            command=lambda: controller.show_frame(LoginFrame)
        )
        next_button2.grid(row=1, column=1, padx=10, pady=(10, 5))

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)




class Reg_1Frame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title_image_frame = ctk.CTkFrame(self, fg_color="transparent")  # Fundal transparent
        title_image_frame.grid(row=1, column=0, columnspan=2, pady=(20, 10))
        title_image_frame.grid_columnconfigure(0, weight=0)
        title_image_frame.grid_columnconfigure(1, weight=1)

        title_label = ctk.CTkLabel(
            title_image_frame,
            text="Hai să-ți faci cont!",
            font=("Arial", 24, "bold"),
            fg_color="transparent"
        )
        title_label.grid(row=1, column=1, padx=(10, 10))

        image_path = r"C:\Users\dumit\Downloads\openart-d4b27951-9176-4ca7-8c1a-2fc507a9d289.png"
        image = Image.open(image_path)
        ctk_image = ctk.CTkImage(image, size=(150, 150))
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=1, column=0, padx=(10, 10))

        username_label = ctk.CTkLabel(self, text="Username:",font=("Arial",14))
        username_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")

        self.username_entry = ctk.CTkEntry(self, width=300)
        self.username_entry.grid(row=2, column=1, padx=10, pady=10, sticky="w")

        email_label = ctk.CTkLabel(self, text="Email:",font=("Arial",14))
        email_label.grid(row=3, column=0, padx=10, pady=10, sticky="e")

        self.email_entry = ctk.CTkEntry(self, width=300)
        self.email_entry.grid(row=3, column=1, padx=10, pady=10, sticky="w")

        parola_label = ctk.CTkLabel(self, text="Parola:",font=("Arial",14))
        parola_label.grid(row=4, column=0, padx=10, pady=10, sticky="e")

        self.parola_entry = ctk.CTkEntry(self, width=300)
        self.parola_entry.grid(row=4, column=1, padx=10, pady=10, sticky="w")

        next_button = ctk.CTkButton(
            self,
            text="Pasul Următor!",
            command=self.validate_entries,
            fg_color="#4CAF50",
            hover_color="#45A049",
            text_color="#FFFFFF",
            width=150,
            height=40,
            font=("Arial", 16)
        )
        next_button.grid(row=5, column=0, columnspan=2, pady=20)

    def validate_entries(self):
        username = self.username_entry.get()
        email = self.email_entry.get()
        parola = self.parola_entry.get()

        if not username or not email or not parola:
            mb.showwarning("Eroare", "Toate câmpurile trebuie completate!")
        else:
            self.controller.show_frame(Reg_2Frame)


class Reg_2Frame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(8, weight=1)


        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title_image_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_image_frame.grid(row=1, column=0, columnspan=2, pady=(20, 10))
        title_image_frame.grid_columnconfigure(0, weight=0)
        title_image_frame.grid_columnconfigure(1, weight=1)

        title_label = ctk.CTkLabel(
            title_image_frame,
            text="Acum, hai să ne cunoaștem!",
            font=("Arial", 24, "bold"),
            fg_color="transparent"
        )
        title_label.grid(row=1, column=1, padx=(10, 10))

        image_path = r"C:\Users\dumit\Downloads\openart-54d7c22f-ffe4-4a00-ab6f-3940c0742956.png"
        image = Image.open(image_path)
        ctk_image = ctk.CTkImage(image, size=(200, 200))
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=1, column=0, padx=(10, 10))

        varsta_label = ctk.CTkLabel(self, text="Vârstă:",font=("Arial",14))
        varsta_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")

        self.varsta_entry = ctk.CTkEntry(self, placeholder_text="",width=300)
        self.varsta_entry.grid(row=2, column=1, padx=10, pady=10, sticky="w")

        gen_label = ctk.CTkLabel(self, text="Gen:",font=("Arial",14))
        gen_label.grid(row=3, column=0, padx=10, pady=10, sticky="e")

        self.gen_combobox = ctk.CTkComboBox(
            self,
            values=["female", "male", "other"],
            width=300  # Matches the size of other input fields
        )
        self.gen_combobox.grid(row=3, column=1, padx=10, pady=10, sticky="w")

        greutate_label = ctk.CTkLabel(self, text="Greutate:",font=("Arial",14))
        greutate_label.grid(row=4, column=0, padx=10, pady=10, sticky="e")

        self.greutate_entry = ctk.CTkEntry(self, placeholder_text="",width=300)
        self.greutate_entry.grid(row=4, column=1, padx=10, pady=10, sticky="w")

        inaltime_label = ctk.CTkLabel(self, text="Înălțime:",font=("Arial",14))
        inaltime_label.grid(row=5, column=0, padx=10, pady=10, sticky="e")

        self.inaltime_entry = ctk.CTkEntry(self, placeholder_text="",width=300)
        self.inaltime_entry.grid(row=5, column=1, padx=10, pady=10, sticky="w")

        act_label = ctk.CTkLabel(self, text="Activitate fizică:",font=("Arial",14))
        act_label.grid(row=6, column=0, padx=10, pady=10, sticky="e")

        self.act_combobox = ctk.CTkComboBox(
            self,
            values=["active", "very active", "less active", "sedentary"],
            width=300
        )
        self.act_combobox.grid(row=6, column=1, padx=10, pady=10, sticky="w")

        next_button = ctk.CTkButton(
            self,
            text="Pasul Următor!",
            command=self.validate_entries,
            fg_color="#4CAF50",
            hover_color="#45A049",
            width=150,
            height=40,
            font=("Arial", 16)
        )
        next_button.grid(row=7, column=0, columnspan=2, pady=20)

    def validate_entries(self):
        varsta = self.varsta_entry.get()
        greutate = self.greutate_entry.get()
        inaltime = self.inaltime_entry.get()


        if not varsta or not greutate or not inaltime:
            mb.showwarning("Eroare", "Toate câmpurile trebuie completate!")
        else:
            self.controller.show_frame(Reg_3Frame)


class Reg_3Frame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=0)
        self.grid_rowconfigure(5, weight=0)
        self.grid_rowconfigure(6, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title_image_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_image_frame.grid(row=0, column=0, columnspan=2, pady=(20, 10))
        title_image_frame.grid_columnconfigure(0, weight=0)
        title_image_frame.grid_columnconfigure(1, weight=1)

        title_label = ctk.CTkLabel(
            title_image_frame,
            text="Ce obiectiv ai?",
            font=("Arial", 24, "bold"),
            fg_color="transparent"
        )
        title_label.grid(row=0, column=1, padx=(10, 10))

        image_path = r"C:\Users\dumit\Downloads\openart-54d7c22f-ffe4-4a00-ab6f-3940c0742956.png"
        image = Image.open(image_path)
        ctk_image = ctk.CTkImage(image, size=(200, 200))
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=0, column=0, padx=(10, 10))

        slabeste_button = ctk.CTkButton(
            self,
            text="Slăbește\nAdoptă un regim hipocaloric pentru a reduce greutatea.",
            font=("Arial", 14),
            height=60,
            width=300,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: self.select_objective("slabeste")
        )
        slabeste_button.grid(row=1, column=0, columnspan=2, padx=20, pady=10)

        mentin_button = ctk.CTkButton(
            self,
            text="Mă mențin\nMenține-ți greutatea actuală prin echilibru caloric.",
            font=("Arial", 14),
            height=60,
            width=300,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: self.select_objective("mentin")
        )
        mentin_button.grid(row=2, column=0, columnspan=2, padx=20, pady=10)

        cresc_button = ctk.CTkButton(
            self,
            text="Cresc în greutate\nAdoptă un regim hipercaloric pentru masă musculară.",
            font=("Arial", 14),
            height=60,
            width=300,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: self.select_objective("cresc")
        )
        cresc_button.grid(row=3, column=0, columnspan=2, padx=20, pady=10)

        self.custom_button = ctk.CTkButton(
            self,
            text="Personalizat\nDefinește-ți propriul obiectiv manual.",
            font=("Arial", 14),
            height=60,
            width=300,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=self.activate_custom_input
        )
        self.custom_button.grid(row=4, column=0, columnspan=2, padx=20, pady=10)

        # Placeholder for custom input
        self.custom_input_frame = None

    def select_objective(self, objective):
        print(f"Selected objective: {objective}")
        self.controller.show_frame(JurnalFrame)

    def activate_custom_input(self):
        if self.custom_input_frame:
            self.custom_input_frame.destroy()

        self.custom_input_frame = ctk.CTkFrame(self)
        self.custom_input_frame.grid(row=5, column=0, columnspan=2, pady=(10, 20))

        input_label = ctk.CTkLabel(self.custom_input_frame, text="Introduceți caloriile țintă:", font=("Arial", 14))
        input_label.grid(row=0, column=0, padx=10, pady=5)

        self.calorie_entry = ctk.CTkEntry(self.custom_input_frame, placeholder_text="Ex: 2000", width=200)
        self.calorie_entry.grid(row=0, column=1, padx=10, pady=5)

        submit_button = ctk.CTkButton(
            self.custom_input_frame,
            text="Submit",
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=self.submit_custom_calories
        )
        submit_button.grid(row=1, column=0, columnspan=2, pady=10)

    def submit_custom_calories(self):
        calories = self.calorie_entry.get()
        if calories.isdigit():
            print(f"Custom calorie target set to: {calories}")
            self.controller.show_frame(JurnalFrame)
        else:
            error_label = ctk.CTkLabel(self.custom_input_frame, text="Vă rugăm să introduceți un număr valid!",
                                       text_color="red")
            error_label.grid(row=2, column=0, columnspan=2, pady=5)


class LoginFrame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=0)
        self.grid_rowconfigure(2, weight=0)
        self.grid_rowconfigure(3, weight=0)
        self.grid_rowconfigure(4, weight=1)

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)

        title_image_frame = ctk.CTkFrame(self, fg_color="transparent")
        title_image_frame.grid(row=0, column=0, columnspan=2, pady=(20, 10))
        title_image_frame.grid_columnconfigure(1, weight=0)
        title_image_frame.grid_columnconfigure(1, weight=1)

        title_label = ctk.CTkLabel(
            title_image_frame,
            text="Autentificare",
            font=("Arial", 24, "bold"),
            fg_color="transparent"
        )
        title_label.grid(row=1, column=1, padx=(10, 10))

        image_path = r"C:\Users\dumit\Downloads\openart-54d7c22f-ffe4-4a00-ab6f-3940c0742956.png"
        image = Image.open(image_path)
        ctk_image = ctk.CTkImage(image, size=(200, 200))
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=1, column=0, padx=(10, 10))

        username_label = ctk.CTkLabel(self, text="Username:",font=("Arial",14))
        username_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")

        self.username_entry = ctk.CTkEntry(self, width=300)
        self.username_entry.grid(row=2, column=1, padx=10, pady=10, sticky="w")

        password_label = ctk.CTkLabel(self, text="Parola:",font=("Arial",14))
        password_label.grid(row=3, column=0, padx=10, pady=10, sticky="e")

        self.password_entry = ctk.CTkEntry(self, width=300, show="*")
        self.password_entry.grid(row=3, column=1, padx=10, pady=10, sticky="w")

        login_button = ctk.CTkButton(
            self,
            text="Autentifică-te!",
            command=self.login,
            fg_color="#4CAF50",
            hover_color="#45A049",
            text_color="#FFFFFF",
            width = 150,
            height = 40,
            font = ("Arial", 16)
        )
        login_button.grid(row=4, column=0, columnspan=2, pady=20)

    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()
        if username == "b" and password == "b":
            self.controller.show_frame(JurnalFrame)
        else:
            mb.showerror("Eroare", "Username sau parola incorecte.")

class JurnalFrame(ctk.CTkFrame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.objective = 2000
        self.consumed = 0

        self.grid_rowconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=2)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=2)

        self.create_left_panel()

        self.create_top_panels()

        self.create_bottom_panel()

    def create_left_panel(self):

        left_panel = ctk.CTkFrame(self, width=180, corner_radius=15, fg_color="#2B2B2B")
        left_panel.grid(row=0, column=0, rowspan=2, padx=10, pady=10, sticky="nsew")

        username_label = ctk.CTkLabel(
            left_panel,
            text="Utilizator: Username",
            font=("Arial", 16, "bold"),
            text_color="#FFFFFF"
        )
        username_label.pack(pady=(15, 25))

        separator = ctk.CTkFrame(left_panel, height=2, fg_color="#444444")
        separator.pack(fill="x", pady=10)

        info_labels = [
            "IMC: 22.5",
            "BMR: 1500 kcal",
        ]
        for text in info_labels:
            label = ctk.CTkLabel(left_panel, text=text, font=("Arial", 14), text_color="#CFCFCF")
            label.pack(pady=5)

        separator = ctk.CTkFrame(left_panel, height=2, fg_color="#444444")
        separator.pack(fill="x", pady=10)

        buttons = [
            ("Upgrade Măsurători", self.open_measurements_window),
            ("Setează Obiective", self.open_set_objective_window),
            ("Alimente Personalizate", self.open_custom_foods_window),
        ]
        for text, command in buttons:
            btn = ctk.CTkButton(
                left_panel,
                text=text,
                command=command,
                fg_color="#4CAF50",
                hover_color="#45A049",
                text_color="#FFFFFF",
                corner_radius=10
            )
            btn.pack(pady=10)

        title_image_frame = ctk.CTkFrame(left_panel, fg_color="transparent")
        title_image_frame.pack(pady=(30, 70), side="bottom")

        image_path = r"C:\Users\dumit\Downloads\openart-05ff92a0-9ff5-4953-b5ca-bc2393a5dadc.png"
        image = Image.open(image_path)
        ctk_image = ctk.CTkImage(image, size=(250, 250))
        image_label = ctk.CTkLabel(title_image_frame, image=ctk_image, text="")
        image_label.grid(row=0, column=0, padx=(10, 10))

    def create_top_panels(self):
        top_left_frame = ctk.CTkFrame(self, height=150, corner_radius=10, fg_color="#3A3A3A")
        top_left_frame.grid(row=0, column=1, padx=10, pady=(10, 5), sticky="nsew")
        top_left_frame.grid_propagate(False)
        self.create_top_left_panel(top_left_frame)

        top_right_frame = ctk.CTkFrame(self, height=150, corner_radius=10, fg_color="#3A3A3A")
        top_right_frame.grid(row=0, column=2, padx=10, pady=(10, 5), sticky="nsew")
        top_right_frame.grid_propagate(False)
        self.create_top_right_panel(top_right_frame)

    def create_top_left_panel(self, parent):

        objective_label = ctk.CTkLabel(parent, text=f"Obiectiv: {self.objective} kcal", font=("Arial", 14), text_color="#FFFFFF")
        objective_label.pack(pady=10)

        consumed_label = ctk.CTkLabel(parent, text=f"Consumat: {self.consumed} kcal", font=("Arial", 14), text_color="#FFFFFF")
        consumed_label.pack(pady=10)

        canvas = ctk.CTkCanvas(parent, width=100, height=100, bg="#3A3A3A", highlightthickness=0)
        canvas.pack(pady=10)
        self.progress_arc = canvas.create_arc(10, 10, 90, 90, start=90, extent=0, style="arc", outline="#4CAF50", width=8)
        self.progress_text = canvas.create_text(50, 50, text="0%", font=("Arial", 12), fill="#4CAF50")

    def create_top_right_panel(self, parent):
        stats_labels = [
            "Calorii consumate azi: 1200 kcal",
            "Calorii consumate săptămâna asta: 8400 kcal",
            "Calorii consumate luna asta: 36000 kcal",
        ]
        for text in stats_labels:
            label = ctk.CTkLabel(parent, text=text, font=("Arial", 14), text_color="#FFFFFF")
            label.pack(pady=10)

    def create_bottom_panel(self):
        bottom_panel = ctk.CTkScrollableFrame(self, corner_radius=10, fg_color="#2E2E2E")
        bottom_panel.grid(row=1, column=1, columnspan=2, padx=10, pady=10, sticky="nsew")

        meals = ["Mic Dejun", "Prânz", "Cină", "Gustări"]
        self.food_entries = {}

        for meal in meals:
            meal_frame = ctk.CTkFrame(bottom_panel, corner_radius=10, fg_color="#3A3A3A")
            meal_frame.pack(pady=10, fill="x", expand=True)

            meal_label = ctk.CTkLabel(meal_frame, text=meal, font=("Arial", 14, "bold"), text_color="#FFFFFF")
            meal_label.pack(pady=(5, 10), anchor="w")

            consumed_label = ctk.CTkLabel(meal_frame, text=f"Calorii: 0 kcal", font=("Arial", 12), text_color="#CFCFCF")
            consumed_label.pack(pady=(0, 5), anchor="w")

            food_frame = ctk.CTkScrollableFrame(meal_frame, height=100, corner_radius=10, fg_color="#4E4E4E")
            food_frame.pack(pady=5, fill="both", expand=True)

            self.food_entries[meal] = food_frame

            add_food_button = ctk.CTkButton(
                meal_frame,
                text="Adaugă Alimente",
                command=lambda m=meal: self.open_add_food_window(m),
                fg_color="#4CAF50",
                hover_color="#45A049",
                text_color="#FFFFFF",
                corner_radius=10
            )
            add_food_button.pack(pady=10, anchor="e")

    def open_measurements_window(self):
        toplevel = ctk.CTkToplevel(self)
        toplevel.title("Upgrade Măsurători")
        toplevel.geometry("400x300")
        toplevel.attributes('-topmost', 1)

        title_label = ctk.CTkLabel(toplevel, text="Actualizează Măsurătorile", font=("Arial", 16, "bold"))
        title_label.pack(pady=20)

        height_label = ctk.CTkLabel(toplevel, text="Înălțime (cm):", font=("Arial", 14))
        height_label.pack(pady=(10, 5))
        height_entry = ctk.CTkEntry(toplevel, placeholder_text="Ex: 170")
        height_entry.pack(pady=5)

        weight_label = ctk.CTkLabel(toplevel, text="Greutate (kg):", font=("Arial", 14))
        weight_label.pack(pady=(10, 5))
        weight_entry = ctk.CTkEntry(toplevel, placeholder_text="Ex: 70")
        weight_entry.pack(pady=5)

        def save_measurements():
                toplevel.destroy()

        save_button = ctk.CTkButton(toplevel, text="Salvează", fg_color="#4CAF50", hover_color="#45A049",text_color="#FFFFFF",command=save_measurements)
        save_button.pack(pady=20)

    def open_set_objective_window(self):
        objective_window = ctk.CTkToplevel(self)
        objective_window.title("Setează Obiectivul")
        objective_window.geometry("400x500")
        objective_window.attributes('-topmost', 1)
        objective_window.minsize(300, 400)

        scrollable_frame = ctk.CTkScrollableFrame(objective_window, width=380)
        scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)
        for i in range(6):
            scrollable_frame.grid_rowconfigure(i, weight=1)
        scrollable_frame.grid_columnconfigure(0, weight=1)

        title_label = ctk.CTkLabel(scrollable_frame, text="Ce obiectiv caloric ai?", font=("Arial", 20, "bold"))
        title_label.grid(row=0, column=0, pady=(20, 10))

        def close_and_select_objective(objective):
            print(f"Obiectiv selectat: {objective}")
            objective_window.destroy()

        custom_input_frame = None

        def activate_custom_input():
            nonlocal custom_input_frame
            if custom_input_frame:
                custom_input_frame.destroy()

            custom_input_frame = ctk.CTkFrame(scrollable_frame)
            custom_input_frame.grid(row=5, column=0, pady=(10, 20), sticky="nsew")

            input_label = ctk.CTkLabel(custom_input_frame, text="Introduceți caloriile țintă:", font=("Arial", 14))
            input_label.grid(row=0, column=0, padx=10, pady=5, sticky="w")

            calorie_entry = ctk.CTkEntry(custom_input_frame, placeholder_text="Ex: 2000")
            calorie_entry.grid(row=0, column=1, padx=10, pady=5, sticky="ew")

            custom_input_frame.grid_columnconfigure(0, weight=1)
            custom_input_frame.grid_columnconfigure(1, weight=2)

            def submit_custom_calories():
                calories = calorie_entry.get()
                if calories.isdigit():
                    print(f"Obiectiv personalizat setat la: {calories} kcal")
                    objective_window.destroy()
                else:
                    error_label = ctk.CTkLabel(custom_input_frame, text="Vă rugăm să introduceți un număr valid!",
                                               text_color="red")
                    error_label.grid(row=2, column=0, columnspan=2, pady=5)

            submit_button = ctk.CTkButton(
                custom_input_frame,
                text="Salvează",
                fg_color="#4CAF50",
                hover_color="#45A049",
                command=submit_custom_calories
            )
            submit_button.grid(row=1, column=0, columnspan=2, pady=10)

        button_width = 280
        slabeste_button = ctk.CTkButton(
            scrollable_frame,
            text="Slăbesc\nAdoptă un regim hipocaloric pentru a reduce greutatea.",
            font=("Arial", 14),
            height=100,
            width=button_width,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: close_and_select_objective("slabesc")
        )
        slabeste_button.grid(row=1, column=0, padx=20, pady=10, sticky="n")

        mentin_button = ctk.CTkButton(
            scrollable_frame,
            text="Mă mențin\nMenține-ți greutatea actuală prin echilibru caloric.",
            font=("Arial", 14),
            height=100,
            width=button_width,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: close_and_select_objective("mentin")
        )
        mentin_button.grid(row=2, column=0, padx=20, pady=10, sticky="n")

        cresc_button = ctk.CTkButton(
            scrollable_frame,
            text="Cresc în greutate\nAdoptă un regim hipercaloric pentru masă musculară.",
            font=("Arial", 14),
            height=100,
            width=button_width,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=lambda: close_and_select_objective("ingras")
        )
        cresc_button.grid(row=3, column=0, padx=20, pady=10, sticky="n")

        custom_button = ctk.CTkButton(
            scrollable_frame,
            text="Personalizat\nDefinește-ți propriul obiectiv manual.",
            font=("Arial", 14),
            height=100,
            width=button_width,
            fg_color="#4CAF50",
            hover_color="#45A049",
            command=activate_custom_input
        )
        custom_button.grid(row=4, column=0, padx=20, pady=10, sticky="n")


    def open_custom_foods_window(self):
        toplevel = ctk.CTkToplevel(self)
        toplevel.title("Alimente Personalizate")
        toplevel.geometry("400x500")
        toplevel.attributes('-topmost', 1)
        toplevel.minsize(300, 400)

        scrollable_frame = ctk.CTkScrollableFrame(toplevel, width=380)
        scrollable_frame.pack(fill="both", expand=True, padx=10, pady=10)

        title_label = ctk.CTkLabel(scrollable_frame, text="Crează Alimente Personalizate", font=("Arial", 20, "bold"))
        title_label.pack(pady=(20, 10))

        food_data = {}
        labels = ["Denumire aliment:", "Brand (opțional):", "Serving size (g):", "Calorii per serving:",
                  "Proteine (g):", "Grăsimi (g):", "Carbohidrați (g):"]
        placeholders = ["Ex: Banane", "Ex: Dole", "Ex: 100", "Ex: 90", "Ex: 1.3", "Ex: 0.3", "Ex: 23"]
        keys = ["name", "brand", "serving_size", "calories", "proteins", "fats", "carbs"]

        entry_frame = ctk.CTkFrame(scrollable_frame)
        entry_frame.pack(fill="x")

        for i, label_text in enumerate(labels):
            label = ctk.CTkLabel(entry_frame, text=label_text, font=("Arial", 14))
            label.grid(row=i, column=0, padx=(10, 5), pady=(2, 0),
                       sticky="w")
            entry = ctk.CTkEntry(entry_frame, placeholder_text=placeholders[i])
            entry.grid(row=i, column=1, padx=(5, 10), pady=(0, 5),
                       sticky="ew")
            food_data[keys[i]] = entry

        entry_frame.grid_columnconfigure(1, weight=1)

        def save_food():
            try:
                food = {}
                for key in keys:
                    value = food_data[key].get()
                    if key not in ["name", "brand"]:
                        if not value:
                            raise ValueError(f"Câmpul {labels[keys.index(key)]} este obligatoriu.")
                        try:
                            value = float(value)
                        except ValueError:
                            raise ValueError(f"Valoarea pentru {labels[keys.index(key)]} trebuie să fie un număr.")
                    food[key] = value

                if not food["name"]:
                    raise ValueError("Câmpul Denumire aliment este obligatoriu.")

                print("Saving food:", food)
                toplevel.destroy()

            except ValueError as e:
                mb.showerror("Eroare", str(e))

        save_button = ctk.CTkButton(scrollable_frame, text="Salvează Aliment", font=("Arial", 14), height=50,
                                    fg_color="#4CAF50", hover_color="#45A049", command=save_food)
        save_button.pack(pady=(10, 20))

    def open_add_food_window(self, meal):
        toplevel = ctk.CTkToplevel(self)
        toplevel.title(f"Adaugă Aliment la {meal}")
        toplevel.geometry("600x500")
        toplevel.attributes('-topmost', 1)
        toplevel.minsize(400, 300)

        title_label = ctk.CTkLabel(
            toplevel,
            text=f"Adaugă Aliment la {meal}",
            font=("Arial", 20, "bold"),
            text_color="#FFFFFF"
        )
        title_label.pack(pady=(20, 10))

        search_frame = ctk.CTkFrame(toplevel, fg_color="#2E2E2E", corner_radius=10)
        search_frame.pack(fill="x", padx=20, pady=(10, 20))

        search_label = ctk.CTkLabel(
            search_frame,
            text="Caută aliment:",
            font=("Arial", 14),
            text_color="#CFCFCF"
        )
        search_label.pack(side="left", padx=(10, 5))

        search_entry = ctk.CTkEntry(
            search_frame,
            placeholder_text="Introduceți denumirea alimentului...",
            width=300
        )
        search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))

        search_button = ctk.CTkButton(
            search_frame,
            text="Caută",
            fg_color="#4CAF50",
            hover_color="#45A049",
            text_color="#FFFFFF",
            corner_radius=10
        )
        search_button.pack(side="left", padx=(5, 10))

        separator = ctk.CTkFrame(toplevel, height=2, fg_color="#444444")
        separator.pack(fill="x", padx=20, pady=10)

        food_list_frame = ctk.CTkScrollableFrame(
            toplevel,
            fg_color="#2E2E2E",
            corner_radius=10,
            width=560,
            height=200
        )
        food_list_frame.pack(fill="both", expand=True, padx=20, pady=(10, 20))

        button_frame = ctk.CTkFrame(toplevel, fg_color="transparent")
        button_frame.pack(pady=(10, 20))

        add_button = ctk.CTkButton(
            button_frame,
            text="Adaugă Aliment",
            fg_color="#4CAF50",
            hover_color="#45A049",
            text_color="#FFFFFF",
            corner_radius=10,
            width=150
        )
        add_button.pack(side="left", padx=10)

        cancel_button = ctk.CTkButton(
            button_frame,
            text="Anulează",
            fg_color="#FF4C4C",
            hover_color="#E04343",
            text_color="#FFFFFF",
            corner_radius=10,
            width=150,
            command=toplevel.destroy
        )
        cancel_button.pack(side="left", padx=10)


if __name__ == "__main__":
    app = MainApp()
    app.mainloop()

