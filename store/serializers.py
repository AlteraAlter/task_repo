from rest_framework import serializers
from .models import Furniture, Order


class FurnitureSerializer(serializers.ModelSerializer):
    class Meta:
        model = Furniture
        fields = '__all__'


class OrderSerializer(serializers.ModelSerializer):
    items = FurnitureSerializer(many=True, read_only=True)
    total_price = serializers.FloatField(read_only=True)

    class Meta:
        model = Order
        fields = '__all__'
