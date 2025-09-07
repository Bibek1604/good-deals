from django.contrib.auth import get_user_model, login
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from google.oauth2 import id_token
from google.auth.transport import requests as grequests

User = get_user_model()
GOOGLE_CLIENT_ID = "<YOUR_GOOGLE_OAUTH_CLIENT_ID>"  # replace

class GoogleSignInView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        token = request.data.get("credential")
        if not token:
            return Response({"detail": "Missing credential"}, status=400)
        try:
            info = id_token.verify_oauth2_token(token, grequests.Request(), GOOGLE_CLIENT_ID)
            sub = info["sub"]
            email = info.get("email")
        except Exception:
            return Response({"detail": "Invalid Google token"}, status=400)

        user, _ = User.objects.get_or_create(email=email, defaults={"username": email or sub})
        profile = getattr(user, "profile", None)
        if profile is None:
            from .models import UserProfile
            profile = UserProfile.objects.create(user=user)

        profile.google_sub = sub
        profile.is_verified = True
        profile.save(update_fields=["google_sub", "is_verified"])

        login(request, user)
        return Response({"ok": True, "user": profile.public()}, status=200)
