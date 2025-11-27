from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from app.database.db import add_contact

class AddContactScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.build_ui()

    def build_ui(self):
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        layout.add_widget(Label(text='Agregar Contacto', font_size=24, size_hint=(1, 0.1)))

        self.first_name_input = TextInput(hint_text='Nombre', multiline=False)
        self.last_name_input = TextInput(hint_text='Apellido', multiline=False)

        layout.add_widget(self.first_name_input)
        layout.add_widget(self.last_name_input)

        btn_save = Button(text='Guardar',
                          background_color=(0.1, 0.7, 0.1, 1),
                          color=(1, 1, 1, 1),
                          background_normal='',
                          size_hint=(1, 0.15))
        btn_save.bind(on_press=self.save_contact)

        btn_back = Button(text='Volver',
                          background_color=(0.8, 0.1, 0.1, 1),
                          color=(1, 1, 1, 1),
                          background_normal='',
                          size_hint=(1, 0.15))
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'main_menu'))

        layout.add_widget(btn_save)
        layout.add_widget(btn_back)

        self.add_widget(layout)

    def save_contact(self, instance):
        first_name = self.first_name_input.text.strip()
        last_name = self.last_name_input.text.strip()
        if first_name and last_name:
            add_contact(first_name, last_name)
            self.manager.current = 'main_menu'
