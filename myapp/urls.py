from django.urls import path, re_path
from .views import create_message, update_message, delete_message, get_message


urlpatterns = [
    path('create-message/', create_message, name='create_message'),
    path('update-message/<int:message_id>/', update_message, name='update_message'),
    path('delete-message/<int:message_id>/', delete_message, name='delete_message'),
    # GET all messages or specific message by ID
    re_path(r'^get-message(?:/(?P<message_id>\d+))?/$', get_message, name='get_message'),
]
