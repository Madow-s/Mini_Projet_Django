
from django.contrib import admin
from django.urls import path
from monapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',accueil, name='accueil'),
    path('apropos/', apropos, name='apropos'),
    path('contact/', contact, name='contact'),

]
