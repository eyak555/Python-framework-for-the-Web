from rest_framework import permissions


class IsChargeur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « chargeur »."""

    message = "Réservé aux chargeurs."

    def has_permission(self, request, view):
        user = request.user
        return bool(
            user
            and user.is_authenticated
            and user.role == 'C'
        )


class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """Accès à une expédition réservé à son entreprise ou à un admin."""

    message = "Vous n'êtes pas propriétaire de cette ressource."

    def has_object_permission(self, request, view, obj):
        user = request.user
        if not user or not user.is_authenticated:
            return False

        if user.role == 'admin':
            return True

        return obj.entreprise.gerant_id == user.pk
