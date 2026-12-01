from rest_framework import serializers
from .models import Offre


class OffreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Offre
        fields = '__all__'
        read_only_fields = ['date_proposition', 'created_at', 'updated_at']

    def validate_Entreprise(self, value):
        if value.type_entreprise != 'T':
            raise serializers.ValidationError("Une offre ne peut être créée que par un transporteur.")
        return value
