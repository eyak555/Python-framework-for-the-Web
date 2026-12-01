from rest_framework import serializers
from .models import Expedition

class ExpeditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expedition
        fields = '__all__'
        read_only_fields = ['reference', 'created_at', 'updated_at', 'entreprise']

    def validate_poids(self, value):
        if value<=0:
            raise serializers.ValidationError("Le poids doit être supérieur à zéro.")
        return value
    
    def validate_entreprise(self, value):
        if value.type_entreprise != 'C':
            raise serializers.ValidationError("Une expedition ne peut être créée que par un chargeur.")
        return value

    