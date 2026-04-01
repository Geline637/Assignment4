from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import JobPosting
from .serializers import JobPostingSerializer
from django.views.generic import TemplateView

# Add this above your API views
class DemoDashboardView(TemplateView):
    template_name = 'content/demo.html'

# Custom Pagination
class JobPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'

class JobListAPIView(generics.ListAPIView):
    queryset = JobPosting.objects.all().order_by('-created_at')
    serializer_class = JobPostingSerializer
    pagination_class = JobPagination

    # Search Engine Features
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['location']  # Filter by location
    search_fields = ['title', 'description']  # Search in title and description
    ordering_fields = ['created_at']  # Allow ordering by created_at
    ordering = ['-created_at']  # Default ordering: newest first

class JobDetailAPIView(generics.RetrieveAPIView):
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer
    # No permission classes strictly required here because
    # the serializer handles the read-only paywall logic securely.