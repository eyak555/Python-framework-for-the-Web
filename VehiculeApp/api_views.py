from rest_framework import viewsets
from VehiculeApp.models import Vehicule
from VehiculeApp.serializers import VehiculeSerializer


class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = Vehicule.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer
    
