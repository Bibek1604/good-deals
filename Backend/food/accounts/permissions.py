from rest_framework.permissions import BasePermission

class VerifiedOnly(BasePermission):
    message = "Verified account required."
    def has_permission(self, request, view):
        u = request.user
        return bool(u and u.is_authenticated and hasattr(u, "profile") and u.profile.is_verified)
