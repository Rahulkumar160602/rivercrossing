from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("reset/", views.reset, name="reset"),
    path("move/<str:item>/", views.make_move, name="move"),
]
