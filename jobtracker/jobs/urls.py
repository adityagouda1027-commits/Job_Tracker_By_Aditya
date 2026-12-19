from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views
from .api import JobViewSet

router = DefaultRouter()
router.register("jobs", JobViewSet, basename="api-job")

urlpatterns = [
    path("", views.job_list, name="job_list"),
    path("signup/", views.signup, name="signup"),
    path("add/", views.job_create, name="job_create"),
    path("<int:pk>/edit/", views.job_update, name="job_update"),
    path("<int:pk>/delete/", views.job_delete, name="job_delete"),
    path("api/", include(router.urls)),
]
