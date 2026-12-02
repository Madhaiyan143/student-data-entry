from django.urls import path
from.views import homepage,about,boost

urlpatterns = [
    path('home/',homepage),
    path('about/',about),
    path('boost/',boost),
    
]
