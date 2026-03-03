from rest_framework.permissions import BasePermission

from .services import is_pro_user


class IsProUser(BasePermission):
    message = "This feature requires a Pro subscription."

    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and is_pro_user(user))

