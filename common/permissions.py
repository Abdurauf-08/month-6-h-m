from rest_framework.permissions import BasePermission, SAFE_METHODS
from django.utils import timezone
from datetime import timedelta

class IsAnonymous(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS


class IsOwner(BasePermission):
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_authenticated and not request.user.is_staff)

    def has_object_permission(self, request, view, obj):
        return obj.owner == request.user

class IsModerator(BasePermission):
    def has_permission(self, request, view):
       return bool(request.user.is_authenticated and request.user.is_staff and request.method != 'POST')

    def has_object_permission(self, request, view, obj):
        return True

    
class CanEdit(BasePermission):
    def has_object_permission(self, request, view, obj):
        time_passed = timezone.now() - obj.created_at
        return time_passed <= timedelta(minutes=15)
    