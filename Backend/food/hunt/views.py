from django.db import transaction
from rest_framework import viewsets, mixins, status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from accounts.permissions import VerifiedOnly
from .models import Place, Vote
from .serializers import PlaceListOut, PlaceDetailOut, VoteIn

class PlaceViewSet(mixins.ListModelMixin,
                   mixins.RetrieveModelMixin,
                   viewsets.GenericViewSet):
    queryset = Place.objects.all().order_by("-created_at")

    def get_permissions(self):
        # everyone can read; only verified users can vote
        if self.action in ["vote"]:
            return [VerifiedOnly()]
        return [AllowAny()]

    def get_serializer_class(self):
        return PlaceDetailOut if self.action == "retrieve" else PlaceListOut

    @action(detail=True, methods=["post"])
    def vote(self, request, pk=None):
        place = self.get_object()
        s = VoteIn(data=request.data)
        s.is_valid(raise_exception=True)
        choice = s.validated_data["choice"]

        # ensure session id exists
        if not request.session.session_key:
            request.session.create()
        session_id = request.session.session_key

        with transaction.atomic():
            vote, created = Vote.objects.get_or_create(
                place=place, session_id=session_id, defaults={"choice": choice}
            )
            if not created:
                return Response({"detail":"You already voted"}, status=400)

            if choice == "good":
                place.good_count += 1
            else:
                place.bad_count += 1
            place.save(update_fields=["good_count","bad_count"])

        return Response({
            "ok": True,
            "good_count": place.good_count,
            "bad_count": place.bad_count,
            "total_votes": place.total_votes(),
            "approval_rate": place.approval_rate(),
        }, status=200)

def home(request):
    return render(request, "home.html")