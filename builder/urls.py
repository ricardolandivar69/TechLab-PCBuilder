from django.urls import path
from . import views

app_name = "builder"
urlpatterns = [
    path("", views.index, name="home"),
    path("cotizacion/pdf/", views.quote_pdf, name="quote_pdf"),
]
