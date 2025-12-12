from django.shortcuts import render
from rest_framework import viewsets, permissions, filters
from rest_framework.authentication import TokenAuthentication
from django_filters.rest_framework import DjangoFilterBackend


from .models import Book
from .serializers import BookSerializer
from .pagination import RestrictedPageNumberPagination




class BookViewSet(viewsets.ModelViewSet):
 queryset = Book.objects.all().order_by('-created_at')
serializer_class = BookSerializer


# Authentication and permissions
authentication_classes = (TokenAuthentication,)
permission_classes = [permissions.IsAuthenticatedOrReadOnly]


# Pagination & filtering
pagination_class = RestrictedPageNumberPagination
filter_backends = (DjangoFilterBackend, filters.SearchFilter)
filterset_fields = ('author', 'published')
search_fields = ('title', 'author', 'description')
# Create your views here.
