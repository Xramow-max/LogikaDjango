from django.urls import path
from .views import *

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLiginView.as_view(), name='login'),
    path('logout/', CustomLiginView.as_view(), name='logout')
]

app_name = 'accounts'