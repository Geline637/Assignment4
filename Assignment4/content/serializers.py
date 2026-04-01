from rest_framework import serializers
from .models import JobPosting

class JobPostingSerializer(serializers.ModelSerializer):
    company_name = serializers.SerializerMethodField()
    salary_range = serializers.SerializerMethodField()
    application_link = serializers.SerializerMethodField()

    class Meta:
        model = JobPosting
        fields = ['id', 'title', 'description', 'location', 'company_name', 'salary_range', 'application_link', 'created_at']

    def get_company_name(self, obj):
        return self._get_masked_field(obj, 'company_name')

    def get_salary_range(self, obj):
        return self._get_masked_field(obj, 'salary_range')

    def get_application_link(self, obj):
        return self._get_masked_field(obj, 'application_link')

    def _get_masked_field(self, obj, field_name):
        request = self.context.get('request')

        # Check if user is authenticated and has premium subscription
        if request and request.user.is_authenticated:
            if hasattr(request.user, 'userprofile') and request.user.userprofile.has_active_subscription:
                return getattr(obj, field_name)

        # For non-premium users, return masked content
        return "🔒 Premium Feature"