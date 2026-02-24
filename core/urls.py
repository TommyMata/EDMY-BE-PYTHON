from django.urls import path
from .views import login_view, tours_list

urlpatterns = [
    path('login/', login_view, name='login'),
    path('tours/', tours_list, name='tours-list'),
]
