from django.urls import path
from .views import register_api

urlpatterns = [
    path('register/', register_api, name='register_api'),
    # path('login/', LoginView.as_view(), name='login'),
]
