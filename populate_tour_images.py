import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'migration.settings')
django.setup()

from core.models import Tour, TourImage
from datetime import datetime, timedelta

# Crear algunos tours de ejemplo si no existen
if Tour.objects.count() == 0:
    tours_data = [
        {
            'name': 'Adventure Waterfall Tour',
            'description': 'Experience the beauty of natural waterfalls with thrilling activities',
            'destination': 'Costa Rica',
            'price': 250.00,
            'duration_days': 3,
            'max_capacity': 15,
        },
        {
            'name': 'Rapids Rafting Experience', 
            'description': 'Navigate exciting rapids with professional guides',
            'destination': 'Ecuador',
            'price': 180.00,
            'duration_days': 2,
            'max_capacity': 12,
        },
        {
            'name': 'Mountain Stream Adventure',
            'description': 'Explore pristine mountain streams and hidden pools',
            'destination': 'Colombia',
            'price': 300.00,
            'duration_days': 4,
            'max_capacity': 10,
        }
    ]
    
    for tour_data in tours_data:
        tour_data['start_date'] = datetime.now() + timedelta(days=30)
        tour_data['end_date'] = tour_data['start_date'] + timedelta(days=tour_data['duration_days'])
        Tour.objects.create(**tour_data)

# Lista de nombres de imágenes
image_names = [
    'image00001', 'image00003', 'image00007', 'image00015', 
    'image00023', 'image00027', 'image00031', 'image00032', 
    'image00033', 'image00034', 'image00037'
]

# Obtener todos los tours
tours = Tour.objects.all()
tour_count = tours.count()

print(f"Tours disponibles: {tour_count}")
print(f"Imágenes a distribuir: {len(image_names)}")

# Distribuir imágenes entre tours
images_per_tour = len(image_names) // tour_count if tour_count > 0 else 0
remaining_images = len(image_names) % tour_count if tour_count > 0 else len(image_names)

image_index = 0
for i, tour in enumerate(tours):
    # Calcular cuántas imágenes asignar a este tour
    num_images = images_per_tour
    if i < remaining_images:
        num_images += 1
    
    print(f"\nTour: {tour.name}")
    print(f"Imágenes asignadas: {num_images}")
    
    # Asignar imágenes al tour
    for j in range(num_images):
        if image_index < len(image_names):
            image_url = f"{image_names[image_index]}.jpg"
            TourImage.objects.create(tour=tour, image_url=image_url)
            print(f"  - {image_url}")
            image_index += 1

print(f"\n✅ Distribución completada!")
print(f"Total de imágenes asignadas: {TourImage.objects.count()}")

# Mostrar resumen final
print("\n📊 RESUMEN FINAL:")
for tour in tours:
    images = tour.images.all()
    print(f"\n🎯 {tour.name}:")
    print(f"   Destino: {tour.destination}")
    print(f"   Precio: ${tour.price}")
    print(f"   Imágenes ({images.count()}):")
    for img in images:
        print(f"     - {img.image_url}")