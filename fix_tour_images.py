import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'migration.settings')
django.setup()

from core.models import Tour, TourImage

# Limpiar imágenes existentes que apuntan a tours inexistentes
print("🗑️  Limpiando imágenes con tour_ids incorrectos...")
TourImage.objects.all().delete()

# Lista de nombres de imágenes (como me los mostraste)
image_names = [
    'image00001', 'image00003', 'image00007', 'image00015', 
    'image00023', 'image00027', 'image00031', 'image00032', 
    'image00033', 'image00034', 'image00037'
]

# Obtener tours existentes con IDs correctos
tours = Tour.objects.all().order_by('id')
print(f"📋 Tours encontrados: {tours.count()}")
for tour in tours:
    print(f"   - ID {tour.id}: {tour.name}")

# Distribuir las 11 imágenes entre los 4 tours
tour_list = list(tours)
images_per_tour = len(image_names) // len(tour_list)
remaining_images = len(image_names) % len(tour_list)

print(f"\n🖼️  Distribuyendo {len(image_names)} imágenes entre {len(tour_list)} tours")
print(f"   - Imágenes base por tour: {images_per_tour}")
print(f"   - Imágenes extra: {remaining_images}")

image_index = 0
for i, tour in enumerate(tour_list):
    # Calcular cuántas imágenes asignar a este tour
    num_images = images_per_tour
    if i < remaining_images:
        num_images += 1
    
    print(f"\n🎯 Tour ID {tour.id}: {tour.name}")
    print(f"   Asignando {num_images} imágenes:")
    
    # Asignar imágenes al tour
    for j in range(num_images):
        if image_index < len(image_names):
            image_url = f"{image_names[image_index]}.jpg"
            TourImage.objects.create(tour=tour, image_url=image_url)
            print(f"     ✅ {image_url}")
            image_index += 1

print(f"\n🎉 ¡Corrección completada!")
print(f"📊 Total de imágenes asignadas: {TourImage.objects.count()}")

# Verificación final
print("\n🔍 VERIFICACIÓN FINAL:")
for tour in tours:
    images = tour.images.all()
    print(f"\n🎯 Tour ID {tour.id}: {tour.name}")
    print(f"   Precio: ${tour.price}")
    print(f"   Imágenes ({images.count()}):")
    for img in images:
        print(f"     - {img.image_url}")