from rest_framework import permissions
from apps.rayon.models import Rayon


class IsMahallaStaff(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        if request.user in obj.staff.all():
            return True
        return False


class IsRayonCreator(permissions.BasePermission):
    def has_permission(self, request, view):
        rayon = Rayon.objects.filter(user=request.user).first()
        if rayon:
            return True
        return False