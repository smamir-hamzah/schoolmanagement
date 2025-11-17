
from django.urls import path
from .views import *
urlpatterns = [
    path('', home_view, name='home'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('register/', register_view, name='register'),
    path('forget/', forget_view, name='forget'),
    path('otp/', otp_view, name='otp'),
    path('teacher/', teacher, name='teacher'),
    path('base/', base_view, name='base'),
   


    
   
]
