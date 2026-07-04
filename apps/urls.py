from django.urls import path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

# Viewlarni chaqirib olamiz
from .views import (
    CategoryListCreateView, CategoryDetailView,
    MenuItemListCreateView, MenuItemDetailView,
    OrderListCreateView, OrderDetailView
)
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Swagger sozlamalari endi shu yerda
schema_view = get_schema_view(
    openapi.Info(
        title="Food Delivery API",
        default_version='v1',
        description="Tez Qil loyihasi uchun API hujjatlari (apps ichida)",
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)

urlpatterns = [
    # Kategoriya yo'llari
    path('api/categories/', CategoryListCreateView.as_view(), name='category-list'),
    path('api/categories/<int:pk>/', CategoryDetailView.as_view(), name='category-detail'),
    
    # Taomlar (Menu) yo'llari
    path('api/menu-items/', MenuItemListCreateView.as_view(), name='menuitem-list'),
    path('api/menu-items/<int:pk>/', MenuItemDetailView.as_view(), name='menuitem-detail'),
    
    # Buyurtma yo'llari
    path('api/orders/', OrderListCreateView.as_view(), name='order-list'),
    path('api/orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),

    # JWT Autentifikatsiya
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),

    # Swagger va Redoc docs
    path('swagger/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]