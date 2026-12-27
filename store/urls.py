from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register("", CategoryAPIView, basename="categories")

urlpatterns = [
    path("categories/", include(router.urls)),
]
