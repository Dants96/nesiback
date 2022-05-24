from django.urls import path
from .views import MsmView
urlpatterns = [
    path('enviar/', MsmView.as_view(), name='enviar_msm')
]