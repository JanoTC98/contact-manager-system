from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from app.database.db import delete_contact

class ViewContactScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.contact = None
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        self.name_label = Label(font_size=24, size_hint=(1, 0.2))
        self.layout.add_widget(self.name_label)
        self.add_widget(self.layout)

    def set_contact(self, contact):
        self.contact = contact
        self.name_label.text = f"{contact[1]} {contact[2]}"

        # Botones
        self.layout.clear_widgets()
        self.layout.add_widget(self.name_label)

        btn_edit = Button(text='Editar',
                          background_color=(0.2, 0.5, 0.8, 1),
                          color=(1, 1, 1, 1),
                          background_normal='',
                          size_hint=(1, 0.15))
        btn_edit.bind(on_press=self.edit_contact)

        btn_delete = Button(text='Eliminar',
                            background_color=(0.9, 0.2, 0.2, 1),
                            color=(1, 1, 1, 1),
                            background_normal='',
                            size_hint=(1, 0.15))
        btn_delete.bind(on_press=self.delete_contact)

        btn_back = Button(text='Volver',
                          background_color=(0.5, 0.5, 0.5, 1),
                          color=(1, 1, 1, 1),
                          background_normal='',
                          size_hint=(1, 0.15))
        btn_back.bind(on_press=lambda x: setattr(self.manager, 'current', 'main_menu'))


        self.layout.add_widget(btn_edit)
        self.layout.add_widget(btn_delete)
        self.layout.add_widget(btn_back)

    def edit_contact(self, instance):
        screen = self.manager.get_screen('edit_contact')
        screen.set_contact(self.contact)
        self.manager.current = 'edit_contact'

    def delete_contact(self, instance):
        if self.contact:
            delete_contact(self.contact[0])
            self.manager.current = 'contact_list'
