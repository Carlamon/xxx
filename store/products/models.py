from django.db import models

# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=256)
    def __str__(self):
        return self.name



class Product(models.Model):
    category = models.ForeignKey(to=Category,on_delete=models.CASCADE,related_name='products',verbose_name='Категория')
    name = models.CharField(max_length=256,verbose_name='Название')
    description = models.TextField(max_length=512,verbose_name='Описание',blank=True,null=True)
    price = models.DecimalField(max_digits=7,decimal_places=2,verbose_name='Цена')
    discount = models.PositiveIntegerField(default=0,verbose_name='Скидка')
    image = models.ImageField(upload_to='products/productsimages/',blank=True,null=True,verbose_name='Изображение')

    def __str__(self):
        return f"{self.name} {self.category__name} ({self.id})"


