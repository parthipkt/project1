from django.urls import path
from instamart.views import *

app_name='theriyum'

urlpatterns = [
    path('second/',second,name='second')
]