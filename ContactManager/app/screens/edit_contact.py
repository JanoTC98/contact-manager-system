from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from app.database.db import update_contact

class EditContactScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.contact = None
        self.build_ui()

    def build_ui(self):
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)

        self.layout.add_widget(Label(text='Editar Contacto', font_size=24, size_hint=(1, 0.1)))

        self.first_name_input = TextInput(hint_text='Nombre', multiline=False)
        self.last_name_input = TextInput(hint_text='Apellido', multiline=False)

        self.layout.add_widget(self.first_name_input)
        self.layout.add_widget(self.last_name_input)

        btn_save = Button(text='Guardar Cambios',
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

        self.layout.add_widget(btn_save)
        self.layout.add_widget(btn_back)

        self.add_widget(self.layout)

    def set_contact(self, contact):
        self.contact = contact
        self.first_name_input.text = contact[1]
        self.last_name_input.text = contact[2]

    def save_contact(self, instance):
        if self.contact:
            update_contact(self.contact[0], self.first_name_input.text, self.last_name_input.text)
            self.manager.current = 'main_menu'
