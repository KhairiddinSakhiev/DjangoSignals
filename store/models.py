from django.db import models
from accounts.models import CustomUser
from datetime import datetime



class SoftDeleteModel(models.Model):
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    
    def delete(self, *args, **kwargs):
        self.is_deleted = True
        self.deleted_at = datetime.now()
        self.save()
        
    def hard_delete(self, *args, **kwargs):
        return super().delete()
    
    class Meta:
        abstract = True

class Category(SoftDeleteModel):
    name = models.CharField(max_length=50)

    
    
class Product(SoftDeleteModel):
    name = models.CharField( max_length=50)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, related_name="category_products", on_delete=models.CASCADE)
    
