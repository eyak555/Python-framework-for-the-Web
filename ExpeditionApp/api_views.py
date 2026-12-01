from rest_framework import permissions, viewsets
from config.permissions import IsChargeur, IsOwnerEntrepriseOrAdmin
from ExpeditionApp.models import Expedition
from ExpeditionApp.serializers import ExpeditionSerializer


class ExpeditionViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all().order_by('-created_at')
    serializer_class = ExpeditionSerializer

    def get_permissions(self):
        if self.action == 'create':
            return [
                permissions.IsAuthenticated(),
                IsChargeur(),
            ]

        if self.action in ('update', 'partial_update', 'destroy'):
            return [
                permissions.IsAuthenticated(),
                IsOwnerEntrepriseOrAdmin(),
            ]

        return [permissions.IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.entreprise)