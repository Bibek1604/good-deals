from django.db import models

class Place(models.Model):
    name = models.CharField(max_length=160, db_index=True)
    category = models.CharField(max_length=20)
    district = models.CharField(max_length=80, db_index=True)
    municipality = models.CharField(max_length=120, db_index=True, blank=True)
    ward = models.PositiveSmallIntegerField(null=True, blank=True)
    locality = models.CharField(max_length=120, blank=True)
    nearby_landmark = models.CharField(max_length=160, blank=True)
    lat = models.FloatField()
    lon = models.FloatField()
    description = models.TextField(blank=True)
    famous_for = models.CharField(max_length=200, blank=True)
    wifi_available = models.BooleanField(default=False)
    price_level = models.PositiveSmallIntegerField(null=True, blank=True)

    good_count = models.PositiveIntegerField(default=0)
    bad_count  = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)

    def total_votes(self):
        return self.good_count + self.bad_count

    def approval_rate(self):
        total = self.total_votes()
        return round((self.good_count / total) * 100, 2) if total > 0 else None

class PlacePhoto(models.Model):
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="photos")
    image = models.ImageField(upload_to="places/%Y/%m/")
    created_at = models.DateTimeField(auto_now_add=True)

class Vote(models.Model):
    VOTE_CHOICES = (("good", "Good"), ("bad", "Bad"))
    place = models.ForeignKey(Place, on_delete=models.CASCADE, related_name="votes")
    session_id = models.CharField(max_length=64, db_index=True)  # temporary identity
    choice = models.CharField(max_length=10, choices=VOTE_CHOICES)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("place", "session_id")
