from rest_framework.viewsets import ModelViewSet
from .serializers import FurnitureSerializer, OrderSerializer
from .models import Furniture, Order


class FurnitureViewSet(ModelViewSet):
    serializer_class = FurnitureSerializer

    def get_queryset(self):
        queryset = Furniture.objects.all()
        category = self.request.query_params.get("category")
        if category:
            queryset = queryset.filter(category=category)
        return queryset


class OrderViewSet(ModelViewSet):
    serializer_class = OrderSerializer

    def get_queryset(self):
        queryset = Order.objects.all()
        email = self.request.query_params.get("email")
        if email:
            queryset = queryset.filter(email=email)
        return queryset
