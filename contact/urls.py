from django.urls import path
from . import views

app_name = "contact"

urlpatterns = [
    path("", views.ContactView.as_view(), name="index"),
    path("done/", views.ContactDoneView.as_view(), name="done"),
]
