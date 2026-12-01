from rest_framework import viewsets
from EntrepriseApp.models import Entreprise
from EntrepriseApp.serializers import EntrepriseSerializer


class EntrepriseViewSet(viewsets.ModelViewSet):
    queryset = Entreprise.objects.all().order_by('-creation_date')
    serializer_class = EntrepriseSerializer
