from django.urls import path
from . import views

urlpatterns = [
    path('', views.Index),
    path('About', views.About),
    path('Contact', views.Contact),
    path('Service', views.Service),
    path('Feedback', views.Feedback),
]