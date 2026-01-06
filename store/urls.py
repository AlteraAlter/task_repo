from rest_framework.routers import DefaultRouter
from .views import FurnitureViewSet, OrderViewSet

router = DefaultRouter()
router.register('furnitures', FurnitureViewSet, basename='furniture')
router.register('orders', OrderViewSet, basename='orders')

urlpatterns = router.urls
