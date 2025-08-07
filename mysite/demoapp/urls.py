
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('',views.homePage,name='index'),
    path('aboutus', views.aboutus, name='aboutus'),
    path('service', views.service, name='service'),
    path('contactus', views.contactus, name='contactus'),
    path('SI',views.SimpleIntrest,name='SI'),
]
