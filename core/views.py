from django.contrib.auth import authenticate
from .models import User, Tour
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
import json

@csrf_exempt
def login_view(request):
	if request.method == 'POST':
		data = json.loads(request.body)
		email = data.get('email')
		password = data.get('password')
		user = authenticate(username=email, password=password)
		if user is not None:
			return JsonResponse({
				'success': True,
				'data': {
					'id': user.id,
					'name': user.username,
					'email': user.email,
					'token': 'token_placeholder'
				},
				'message': 'Login successful'
			})
		else:
			return JsonResponse({
				'success': False,
				'message': 'Invalid credentials'
			}, status=401)
	return JsonResponse({'message': 'Method not allowed'}, status=405)

@csrf_exempt
@require_http_methods(["GET"])
def tours_list(request):
	tours = Tour.objects.filter(is_active=True).prefetch_related('images')
	tours_data = [
		{
			'id': tour.id,
			'name': tour.name,
			'description': tour.description,
			'destination': tour.destination,
			'price': float(tour.price),
			'duration_days': tour.duration_days,
			'max_capacity': tour.max_capacity,
			'start_date': tour.start_date.isoformat() if tour.start_date else None,
			'end_date': tour.end_date.isoformat() if tour.end_date else None,
			'itinerary': tour.itinerary,
			'included_services': tour.included_services,
			'image_url': tour.image_url,
			'images': [{'id': img.id, 'url': img.image_url} for img in tour.images.all()],
			'instagram_url': tour.instagram_url,
			'is_active': tour.is_active,
			'created_at': tour.created_at.isoformat() if tour.created_at else None,
			'updated_at': tour.updated_at.isoformat() if tour.updated_at else None,
		}
		for tour in tours
	]
	return JsonResponse({'success': True, 'data': tours_data, 'message': 'Tours fetched successfully'})
