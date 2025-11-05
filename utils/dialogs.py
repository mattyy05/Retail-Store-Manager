"""
Utility module for displaying user-friendly dialog messages.
Replaces Snackbar with MDDialog for better visibility and user interaction.
"""

from kivymd.uix.dialog import MDDialog
from kivymd.uix.button import MDFlatButton


def show_message(text, title="Notification", duration=None):
    """
    Display a dialog box with a message to the user.
    
    Args:
        text (str): The message to display
        title (str): The dialog title (default: "Notification")
        duration (int): Ignored (kept for compatibility with Snackbar API)
    
    Returns:
        MDDialog: The created dialog instance
    """
    dialog = MDDialog(
        title=title,
        text=str(text),
        buttons=[
            MDFlatButton(
                text="OK",
                theme_text_color="Custom",
                text_color=[0.2, 0.6, 0.2, 1],
                on_release=lambda x: dialog.dismiss()
            ),
        ],
    )
    dialog.open()
    return dialog


def show_error(text, title="Error"):
    """
    Display an error dialog with red styling.
    
    Args:
        text (str): The error message
        title (str): The dialog title (default: "Error")
    
    Returns:
        MDDialog: The created dialog instance
    """
    dialog = MDDialog(
        title=title,
        text=str(text),
        buttons=[
            MDFlatButton(
                text="OK",
                theme_text_color="Custom",
                text_color=[0.8, 0.2, 0.2, 1],
                on_release=lambda x: dialog.dismiss()
            ),
        ],
    )
    dialog.open()
    return dialog


def show_success(text, title="Success"):
    """
    Display a success dialog with green styling.
    
    Args:
        text (str): The success message
        title (str): The dialog title (default: "Success")
    
    Returns:
        MDDialog: The created dialog instance
    """
    dialog = MDDialog(
        title=title,
        text=str(text),
        buttons=[
            MDFlatButton(
                text="OK",
                theme_text_color="Custom",
                text_color=[0.2, 0.6, 0.2, 1],
                on_release=lambda x: dialog.dismiss()
            ),
        ],
    )
    dialog.open()
    return dialog


def show_warning(text, title="Warning"):
    """
    Display a warning dialog with orange/yellow styling.
    
    Args:
        text (str): The warning message
        title (str): The dialog title (default: "Warning")
    
    Returns:
        MDDialog: The created dialog instance
    """
    dialog = MDDialog(
        title=title,
        text=str(text),
        buttons=[
            MDFlatButton(
                text="OK",
                theme_text_color="Custom",
                text_color=[0.8, 0.6, 0.2, 1],
                on_release=lambda x: dialog.dismiss()
            ),
        ],
    )
    dialog.open()
    return dialog
