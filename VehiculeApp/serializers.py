from rest_framework import serializers
from .models import Vehicule


class VehiculeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehicule
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']

    def validate_Entreprise(self, value):
        if value.type_entreprise != 'T':
            raise serializers.ValidationError("Un véhicule ne peut être créé que par un transporteur.")
        return value
