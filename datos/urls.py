from django.urls import path
from .views import MedicoListAPIView, PacienteListAPIView, CitaListAPIView

urlpatterns = [
    path('medicos_list/', MedicoListAPIView.as_view(), name='medicos_list'),
    path('pacientes_list/', PacienteListAPIView.as_view(), name='pacientes_list'),
    path('citas_list/', CitaListAPIView.as_view(), name='citas_list'),
]
