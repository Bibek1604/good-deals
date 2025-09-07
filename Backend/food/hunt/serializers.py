from rest_framework import serializers
from .models import Place, PlacePhoto

class PlacePhotoOut(serializers.ModelSerializer):
    class Meta:
        model = PlacePhoto
        fields = ["image"]

class PlaceListOut(serializers.ModelSerializer):
    approval_rate = serializers.SerializerMethodField()
    total_votes = serializers.SerializerMethodField()

    class Meta:
        model = Place
        fields = [
            "id","name","category","district","municipality","ward",
            "locality","nearby_landmark","lat","lon",
            "wifi_available","price_level","famous_for",
            "good_count","bad_count","total_votes","approval_rate",
        ]

    def get_approval_rate(self, obj): return obj.approval_rate()
    def get_total_votes(self, obj):   return obj.total_votes()

class PlaceDetailOut(serializers.ModelSerializer):
    photos = PlacePhotoOut(many=True, read_only=True)
    approval_rate = serializers.SerializerMethodField()
    total_votes = serializers.SerializerMethodField()

    class Meta:
        model = Place
        fields = [
            "id","name","category","district","municipality","ward",
            "locality","nearby_landmark","lat","lon",
            "description","famous_for","wifi_available","price_level",
            "good_count","bad_count","total_votes","approval_rate",
            "photos",
        ]

    def get_approval_rate(self, obj): return obj.approval_rate()
    def get_total_votes(self, obj):   return obj.total_votes()

class VoteIn(serializers.Serializer):
    choice = serializers.ChoiceField(choices=["good","bad"])
