from rest_framework import serializers
from . models import Product

class ProductSerialzer(serializers.ModelSerializer):
    class Meta:
        model = Product
        # fields = "__all__"
        fields = ['id','name','price','desc']