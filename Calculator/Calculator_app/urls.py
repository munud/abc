from django.urls import path
from . import views

urlpatterns = [
    path('Calculator/',views.calculator,name = 'Calculator'),
    path('text_analyzer/',views.text_analyzer,name = 'text_analyzer'),
    path('', views.calculator, name='home'),
]