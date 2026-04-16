from django.urls import path
from .views import *
urlpatterns=[
path('login',loginpage,name='login'),
path('register',Register,name='register'),
path('logout',logout,name='logout')
]