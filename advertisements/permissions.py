from rest_framework.permissions import BasePermission


class IsOwner(BasePermission):
    """Менять и удалять может только автор."""

    def has_object_permission(self, request, view, obj):
        return obj.creator == request.user