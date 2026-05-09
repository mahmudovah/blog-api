from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework.routers import DefaultRouter
from users.views import MeView, RegisterView
from posts.views import PostViewSet, CategoryViewSet
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView, 
    SpectacularRedocView
)

router = DefaultRouter()

router.register(r'posts', PostViewSet, basename='post'),
router.register(r'categories', CategoryViewSet, basename='category')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/token/', TokenObtainPairView.as_view()),
    path('api/auth/token/refresh/', TokenRefreshView.as_view()),
    path('api/me/', MeView.as_view(), name='me'),
    path('api/auth/register/', RegisterView.as_view(), name='register'),

    path('api/', include(router.urls)),

    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(), name='swagger'),
    path('api/redoc/', SpectacularRedocView.as_view(), name='redoc'),
    
]
