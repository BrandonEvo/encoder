from django.urls import path
from apps.codec.views import main
from apps.codec.callback import *

urlpatterns = [
    path("", main),
    path('loadFormBox/'  , loadFormC),
    path('validateToken/', validateTokenC),
    path('generateToken/', generateTokenC),
    path('getDisciplinas/', getDisciplinasC),
    path('getNdisciplinas/', getNdisciplinasC),
]