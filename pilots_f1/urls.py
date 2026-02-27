from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pilotos/', include('pilots.urls')), # Esto conecta con tu app
]