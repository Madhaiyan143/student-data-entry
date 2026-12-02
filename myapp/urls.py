from django.urls import path
from .views import about, boost, homepage

urlpatterns = [
    path('home/', homepage),
    path('about/', about),
    path('boost/', boost),
]
