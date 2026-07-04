from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # Hamma narsani apps ichidagi urls.py ga jo'natamiz
    path('', include('apps.urls')), 
]