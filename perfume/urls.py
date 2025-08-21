from django.urls import path
from .views import BrandSet, PerfumeSet, UserSet, ReviewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'brands', BrandSet, basename='brand')
router.register(r'perfumes', PerfumeSet, basename='perfume')
router.register(r'users', UserSet, basename='user')
router.register(r'reviews', ReviewSet, basename='review')

urlpatterns = router.urls










