from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from .serializers import CategorySerializer
from .models import *
from rest_framework.decorators import action
from rest_framework.response import Response

class CategoryAPIView(ModelViewSet):
    queryset = Category.objects.filter(is_deleted=False)
    serializer_class = CategorySerializer
    
    @action(detail=True, methods=["get"])
    def hard_delete(self, request, pk=None):
        queryset = self.queryset
        category = queryset.filter(id=pk).first()
        if category:
            print("test")
            category.hard_delete()
            return Response({"message": "category deleted forewer"})
        else:
            return Response({"error": "Category not found"})

    @action(detail=True, methods=["get"])
    def restore(self, request, pk=None):
        queryset = Category.objects.filter(id=pk, is_deleted=True).first()
        if queryset:
            queryset.is_deleted=False
            queryset.deleted_at = None
            queryset.save()
            return Response({"message": "Category restored successfully!"})
        else:
            return Response({"error": "Category not found or isn't deleted"})
        