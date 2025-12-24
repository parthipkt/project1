from django.urls import path
from food.views import *

app_name='theriyala'

urlpatterns = [
    path('first/',first,name='first')
]
