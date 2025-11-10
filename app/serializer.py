from rest_framework import serializers
from .models import Product, Order, OrderItem

'''
class ProductSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=200)
    description = serializers.CharField()
    price = serializers.DecimalField(max_digits=10, decimal_places=2)
    stock = serializers.IntegerField()

    def create(self, validated_data):
        return Product.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.price = validated_data.get('price', instance.price)
        instance.stock = validated_data.get('stock', instance.stock)
        instance.image = validated_data.get('image', instance.image)
        instance.save()
        return instance

'''

# This is an automatic serializer using ModelSerializer.
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = (
            "name",
            "description",
            "price",
            "stock",
        )
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("The price can't be less than zero.")
        return value
    

class OrderItemSerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source = "product.name")
    product_price = serializers.DecimalField(max_digits=10, decimal_places=2, source = "product.price")

    class Meta:
        model = OrderItem
        fields = ("product_name", "product_price", "quantity", "item_subtotal",)
class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField(read_only=True)
    class Meta:
        model = Order
        fields = (
            'order_id',
            'user',
            'created_at',
            'status',
            'items',
            'total_price'
            ) 
    def get_total_price(self, obj):
        return sum([item.item_subtotal for item in obj.items.all()])


class ProductInfoSerializer(serializers.Serializer):
    products = ProductSerializer(many=True)
    count = serializers.IntegerField()
    max_price = serializers.FloatField()
