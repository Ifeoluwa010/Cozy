from django.urls import path
from . import views



urlpatterns = [
    path('', views.cozyy, name='home'),    
    path('about/', views.AboutUs, name='about'),
    path('living_room/', views.Living_room, name='living_room'),
    path('kitchen/', views.Kitchen, name='kitchen'),
    path('contact/', views.Contact, name='contact'),
]