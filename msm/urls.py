from django.urls import path
from views import MsmView
urlpatterns = [
    path('msm/', MsmView.as_view(), name='enviar_msm')
]