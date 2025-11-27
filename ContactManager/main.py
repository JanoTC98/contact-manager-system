from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from app.screens.main_menu import MainMenuScreen
from app.screens.contact_list import ContactListScreen
from app.screens.add_contact import AddContactScreen
from app.screens.edit_contact import EditContactScreen
from app.screens.view_contact import ViewContactScreen


class ContactManagerApp(App):
    def build(self):
        sm = ScreenManager()

        # Agregar todas las pantallas
        sm.add_widget(MainMenuScreen(name='main_menu'))
        sm.add_widget(ContactListScreen(name='contact_list'))
        sm.add_widget(AddContactScreen(name='add_contact'))
        sm.add_widget(EditContactScreen(name='edit_contact'))
        sm.add_widget(ViewContactScreen(name='view_contact'))

        # Establecer la pantalla inicial como el menú principal
        sm.current = 'main_menu'
        return sm


if __name__ == '__main__':
    ContactManagerApp().run()