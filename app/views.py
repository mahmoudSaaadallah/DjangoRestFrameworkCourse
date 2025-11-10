from django.db.models import Max
from django.http import JsonResponse
from app.serializer import ProductSerializer, OrderSerializer, ProductInfoSerializer
from .models import Order, OrderItem, Product
from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.decorators import APIView
from django.shortcuts import get_object_or_404
# Create your views here.
@api_view(["GET"])
def productList(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    if serializer:
        return Response(data={"Products":serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(data={"Message":ProductSerializer.errors}, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def productDetail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    serializer = ProductSerializer(product)
    if serializer:
        return Response(data={"Product":serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(data={"Message":ProductSerializer.errors}, status=status.HTTP_400_BAD_REQUEST)
    

@api_view(["GET"])
def orderList(request):
    orders = Order.objects.prefetch_related('items').all()
    serializer = OrderSerializer(orders, many=True)
    if serializer:
        return Response(data={"Products":serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(data={"Message":ProductSerializer.errors}, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def product_info(request):
    products = Product.objects.all()
    serializer = ProductInfoSerializer({
        'products': products,
        'count': len(products),
        'max_price': products.aggregate(max_price=Max('price'))['max_price'],
    })
    if serializer:
        return Response(data={"Products":serializer.data}, status=status.HTTP_200_OK)
    else:
        return Response(data={"Message":ProductSerializer.errors}, status=status.HTTP_400_BAD_REQUEST)
