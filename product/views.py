from django.shortcuts import render
from rest_framework.views import APIView
from . models import Product
from . serializers import ProductSerialzer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404


class ProductApiView(APIView):
    
    #GET - List all product/get single product
    def get(self,request , pk=None):
        if pk is not None :
            product = get_object_or_404(Product ,id = pk)
            serialzer = ProductSerialzer(product)
            return Response(serialzer.data , status=status.HTTP_200_OK)
        product = Product.objects.all()
        serialzer = ProductSerialzer(product , many=True)
        return Response(serialzer.data , status=status.HTTP_200_OK)
    
    # post -create product

    def post(self,request, format=None):
        serializer = ProductSerialzer(data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' :'product created successfully'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors ,status=status.HTTP_400_BAD_REQUEST)
    
     #PUT - full update product
     
    def put(self,request, pk):
        product = get_object_or_404(Product ,id = pk)
        serializer = ProductSerialzer(product ,data = request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'message' :'product updated'},status=status.HTTP_200_OK)
        return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)

    #PATCH -partial update product
    def patch(self,request, pk):
            product = get_object_or_404(Product ,id = pk)
            serializer = ProductSerialzer(product ,data = request.data, partial=True)
            if serializer.is_valid():
                serializer.save()
                return Response({'message' :'product updated'},status=status.HTTP_200_OK)
            return Response(serializer.errors , status=status.HTTP_400_BAD_REQUEST)
    
    # Delete - delete product
    def delete(self,request , pk):
        # product =product.objects.get(id = pk)
        product = get_object_or_404(Product , id = pk)
        product.delete()
        return Response({'message' : 'product deleted'},status=status.HTTP_200_OK)
        

    
