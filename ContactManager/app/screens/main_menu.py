from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MainMenuScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', spacing=10, padding=20)

        # Título de la aplicación
        title = Label(
            text="Contact Manager",
            font_size=24,
            size_hint_y=0.3,
            color=(0.2, 0.6, 0.8, 1)
        )
        layout.add_widget(title)

        # Botones del menú
        view_contacts_btn = Button(
            text="View All Contacts",
            size_hint_y=0.2,
            on_release=self.go_to_contact_list
        )

        add_contact_btn = Button(
            text="Add New Contact",
            size_hint_y=0.2,
            on_release=self.go_to_add_contact
        )

        layout.add_widget(view_contacts_btn)
        layout.add_widget(add_contact_btn)

        self.add_widget(layout)

    def go_to_contact_list(self, instance):
        self.manager.current = 'contact_list'

    def go_to_add_contact(self, instance):
        self.manager.current = 'add_contact'