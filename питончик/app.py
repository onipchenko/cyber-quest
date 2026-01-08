import customtkinter as ctk
import os
from PIL import Image

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

class CharacterCreatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Создание персонажа")
        self.geometry("900x700")

        self.title_label = ctk.CTkLabel(self, text="Создание персонажа", font=("Arial", 20, "bold"))
        self.title_label.pack(pady=20)

        self.name_frame = ctk.CTkFrame(self)
        self.name_frame.pack(pady=10, padx=20, fill="x")

        self.label_input = ctk.CTkLabel(self.name_frame, text="Имя персонажа:", text_color="gray")
        self.label_input.pack(pady=(10, 0))

        self.entry_name = ctk.CTkEntry(self.name_frame, placeholder_text="Введите имя персонажа...", width=300)
        self.entry_name.pack(pady=5)

        self.check_caps_var = ctk.BooleanVar()
        self.check_caps = ctk.CTkCheckBox(self.name_frame, text="Большие буквы", variable=self.check_caps_var)
        self.check_caps.pack(pady=5)

        self.btn_apply = ctk.CTkButton(self.name_frame, text="Применить", command=self.apply_name)
        self.btn_apply.pack(pady=10)

        self.visual_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.visual_frame.pack(pady=20, fill="both", expand=True)

        self.visual_frame.grid_columnconfigure(0, weight=1)
        self.visual_frame.grid_columnconfigure(1, weight=1)
        self.visual_frame.grid_columnconfigure(2, weight=1)

        self.head_label = ctk.CTkLabel(self.visual_frame, text="Лицо:")
        self.head_label.grid(row=0, column=0, pady=5)

        self.combo_head = ctk.CTkComboBox(self.visual_frame, values=["Стандартное лицо", "Веселое", "Серьезное"], command=self.update_appearance)
        self.combo_head.grid(row=1, column=0, pady=5)

        self.head_preview = ctk.CTkLabel(self.visual_frame, text="", width=150, height=150, fg_color="gray30", corner_radius=10)
        self.head_preview.grid(row=0, column=1, pady=5)

        self.display_name_label = ctk.CTkLabel(self.visual_frame, text="ИМЯ", font=("Arial", 24, "bold"), text_color="gray60")
        self.display_name_label.grid(row=1, column=1, pady=5)

        self.body_preview = ctk.CTkLabel(self.visual_frame, text="", width=150, height=150, fg_color="gray30", corner_radius=10)
        self.body_preview.grid(row=2, column=1, pady=5)

        self.body_label = ctk.CTkLabel(self.visual_frame, text="Тело:")
        self.body_label.grid(row=0, column=2, pady=5)

        self.combo_body = ctk.CTkComboBox(self.visual_frame, values=["Мужское", "Женское", "Неопределённое"], command=self.update_appearance)
        self.combo_body.grid(row=1, column=2, pady=5)

        try:
            self.load_images()
        except Exception:
            pass


        self.stats_frame = ctk.CTkFrame(self)
        self.stats_frame.pack(pady=20, padx=20, fill="x")

        self.label_stats_title = ctk.CTkLabel(self.stats_frame, text="Характеристики персонажа", font=("Arial", 14))
        self.label_stats_title.pack(pady=10)

        self.label_anime = ctk.CTkLabel(self.stats_frame, text="Анимешность:")
        self.label_anime.pack()
        
        self.slider_anime = ctk.CTkSlider(self.stats_frame, from_=0, to=100, command=self.update_anime_label)
        self.slider_anime.set(50) 
        self.slider_anime.pack(pady=5)
        
        self.value_anime = ctk.CTkLabel(self.stats_frame, text="50%")
        self.value_anime.pack(pady=(0, 10))

        self.label_money = ctk.CTkLabel(self.stats_frame, text="Деньги:")
        self.label_money.pack()

        self.slider_money = ctk.CTkSlider(self.stats_frame, from_=0, to=100000, number_of_steps=100, command=self.update_money_label)
        self.slider_money.set(50000)
        self.slider_money.pack(pady=5)

        self.value_money = ctk.CTkLabel(self.stats_frame, text="50,000 P")
        self.value_money.pack(pady=(0, 10))


    def apply_name(self):
        """Обновляет имя над персонажем"""
        name = self.entry_name.get()
        
        if not name:
            name = "ИМЯ" 
        
        if self.check_caps_var.get():
            name = name.upper()
        
        self.display_name_label.configure(text=name)

    def load_images(self):
        """Загружает изображения из папки img и подготавливает CTkImage объекты."""
        script_dir = os.path.dirname(__file__)
        img_dir = os.path.join(script_dir, "img")

        head_map = {
            "Стандартное лицо": "норм.png",
            "Веселое": "весёлый.png",
            "Серьезное": "злой.png",
        }

        body_map = {
            "Мужское": "мужское.png",
            "Женское": "женское.png",
            "Неопределённое": "нормтело.png",
        }

        self.head_images = {}
        self.body_images = {}

        for key, fname in head_map.items():
            path = os.path.join(img_dir, fname)
            try:
                img = Image.open(path)
                self.head_images[key] = ctk.CTkImage(img, size=(150, 150))
            except Exception:
                self.head_images[key] = None

        for key, fname in body_map.items():
            path = os.path.join(img_dir, fname)
            try:
                img = Image.open(path)
                self.body_images[key] = ctk.CTkImage(img, size=(150, 150))
            except Exception:
                self.body_images[key] = None

        h = self.combo_head.get() or "Стандартное лицо"
        b = self.combo_body.get() or "Неопределённое"
        if self.head_images.get(h):
            self.head_preview.configure(image=self.head_images[h], text="")
        if self.body_images.get(b):
            self.body_preview.configure(image=self.body_images[b], text="")

    def update_appearance(self, choice):
        """Обновляет превью лица и тела: если есть загруженные изображения — показывает их, иначе показывает подпись."""
        head_choice = self.combo_head.get()
        body_choice = self.combo_body.get()

        head_img = getattr(self, 'head_images', {}).get(head_choice)
        if head_img:
            self.head_preview.configure(image=head_img, text="")
        else:
            self.head_preview.configure(image=None, text=f"[{head_choice}]")

        body_img = getattr(self, 'body_images', {}).get(body_choice)
        if body_img:
            self.body_preview.configure(image=body_img, text="")
        else:
            self.body_preview.configure(image=None, text=f"[{body_choice}]")

    def update_anime_label(self, value):
        """Обновляет подпись под слайдером анимешности"""
        self.value_anime.configure(text=f"{int(value)}%")

    def update_money_label(self, value):
        """Обновляет подпись под слайдером денег"""
        self.value_money.configure(text=f"{int(value):,} P")

if __name__ == "__main__":
    app = CharacterCreatorApp()
    app.mainloop()