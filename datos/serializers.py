from rest_framework import serializers
from .models import Medico, Paciente, Cita

class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = ['id', 'nombre', 'apellido', 'especialidad', 'rut']

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = ['id', 'nombre', 'apellido', 'rut', 'fecha_nacimiento']

class CitaSerializer(serializers.ModelSerializer):
    paciente = serializers.StringRelatedField() 
    medico = serializers.StringRelatedField()
    

    paciente = serializers.StringRelatedField()
    medico = serializers.StringRelatedField()

    class Meta:
        model = Cita
        fields = ['id', 'paciente', 'medico', 'especialidad', 'fecha', 'hora']
