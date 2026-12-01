#App2 Ka Url

from django.urls import path
from .views import *

urlpatterns = [
     path('signup/',signup,name='signup'),
     path('login/',emplogin,name='login'),
     path('empdashbord/',gotoEmpDashboard,name='empDashboard'),
     path('logout/',llogout,name="logout")
     
]
