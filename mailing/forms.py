from django import forms
from .models import Client, Message, Mailing


class ClientForm(forms.ModelForm):
    """
    Форма для добавления и редактирования клиентов
    """
    class Meta:
        model = Client
        fields = ['email', 'full_name', 'comment']


class MessageForm(forms.ModelForm):
    """
    Форма для создания и редактирования сообщений
    """
    class Meta:
        model = Message
        fields = ['subject', 'body']


class MailingForm(forms.ModelForm):
    """
    Форма для создания и редактирования рассылок
    """
    class Meta:
        model = Mailing
        fields = ['start_time', 'end_time', 'status', 'message', 'clients']
