from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
	pass

class Tour(models.Model):
	name = models.CharField(max_length=255)
	description = models.TextField()
	destination = models.CharField(max_length=255)
	price = models.DecimalField(max_digits=10, decimal_places=2)
	duration_days = models.IntegerField()
	max_capacity = models.IntegerField()
	start_date = models.DateTimeField()
	end_date = models.DateTimeField()
	itinerary = models.JSONField(null=True, blank=True)
	included_services = models.JSONField(null=True, blank=True)
	image_url = models.CharField(max_length=255, null=True, blank=True)
	instagram_url = models.CharField(max_length=500, null=True, blank=True)
	is_active = models.BooleanField(default=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self):
		return self.name

class TourImage(models.Model):
	tour = models.ForeignKey(Tour, related_name='images', on_delete=models.CASCADE)
	image_url = models.CharField(max_length=255)
	created_at = models.DateTimeField(auto_now_add=True)

	def __str__(self):
		return f"{self.tour.name} - {self.image_url}"
