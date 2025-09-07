# hunt/urls.py
from django.urls import path, include
from . import views

from rest_framework.routers import DefaultRouter
from hunt.views import PlaceViewSet  # <-- your viewset

router = DefaultRouter()
router.register(r"places", PlaceViewSet, basename="places")

urlpatterns = [
    path("", views.home, name="home"),
    path("api/", include(router.urls)),  # /api/places/, /api/places/{id}/, /api/places/{id}/vote/
]
