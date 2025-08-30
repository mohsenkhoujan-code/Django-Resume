from django.urls import path
from cdncgi.views import *

urlpatterns = [
    path('rum/',app,name='rum')
]