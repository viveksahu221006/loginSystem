#App1 Ka Url

from django.urls import path
from .views import *

urlpatterns = [
     path('',home,name='index')

]
