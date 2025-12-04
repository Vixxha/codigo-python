from rest_framework import generics
from rest_framework.permissions import IsAuthenticated, AllowAny
from .models import Medico, Paciente, Cita
from .serializers import MedicoSerializer, PacienteSerializer, CitaSerializer

class MedicoListAPIView(generics.ListAPIView):
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer
    permission_classes = [IsAuthenticated]

class PacienteListAPIView(generics.ListAPIView):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer
    permission_classes = [IsAuthenticated]

class CitaListAPIView(generics.ListAPIView):
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer
    permission_classes = [AllowAny]
