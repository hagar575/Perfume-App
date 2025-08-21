from django.db import models
from .models import Perfume, Brand, User, Review
from .serializers import BrandSerializer, PerfumeSerializer, UserSerializer, ReviewSerializer
from rest_framework import viewsets

class BrandSet(viewsets.ModelViewSet):
    queryset = Brand.objects.all()
    serializer_class = BrandSerializer

class PerfumeSet(viewsets.ModelViewSet):
    queryset = Perfume.objects.all()
    serializer_class = PerfumeSerializer

class UserSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer

class ReviewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer

    def get_queryset(self):
        queryset = super().get_queryset()
        search_string = self.request.query_params.get('search_string', None)
        if search_string:
            queryset = queryset.filter(
                models.Q(perfume__name__icontains=search_string)
            )
        return queryset