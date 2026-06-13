from django.urls import path
from .views import DepartmentViewSet

create = DepartmentViewSet.as_view({'post': 'create_department'})

urlpatterns = [
    path('departments/', create, name='departments-create'),
]
