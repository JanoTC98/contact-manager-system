from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from app.database.db import get_all_contacts

class ContactListScreen(Screen):
    def on_pre_enter(self):
        self.clear_widgets()
        layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        layout.add_widget(Label(text='Lista de Contactos', font_size=24, size_hint=(1, 0.1)))

        scroll = ScrollView(size_hint=(1, 0.8))
        contact_layout = BoxLayout(orientation='vertical', spacing=10, size_hint_y=None)
        contact_layout.bind(minimum_height=contact_layout.setter('height'))

        for contact in get_all_contacts():
            name = f"{contact[1]} {contact[2]}"
            btn = Button(text=name,
                         size_hint_y=None,
                         height=50,
                         background_color=(0.1, 0.5, 0.8, 1),
                         color=(1, 1, 1, 1),
                         background_normal='',
                         border=(10, 10, 10, 10))
            btn.bind(on_press=lambda instance, c=contact: self.view_contact(c))
            contact_layout.add_widget(btn)

        scroll.add_widget(contact_layout)
        layout.add_widget(scroll)

        btn_back = Button(text='Volver',
                          size_hint=(1, 0.1),
                          background_color=(0.8, 0.1, 0.1, 1),
                          color=(1, 1, 1, 1),
                          background_normal='',
                          border=(10, 10, 10, 10))
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'main_menu'))
        layout.add_widget(btn_back)

        self.add_widget(layout)

    def view_contact(self, contact):
        screen = self.manager.get_screen('view_contact')
        screen.set_contact(contact)
        self.manager.current = 'view_contact'
