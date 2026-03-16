# transacciones/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'transacciones', views.TransaccionViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]