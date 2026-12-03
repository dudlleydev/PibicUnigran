from django.urls import path

from apps.courses.views import (
    CourseListView,
    CourseCreateView,
    CourseUpdateView,
    CourseDeleteView,
)

app_name = 'courses'

urlpatterns = [
    path('listar/', CourseListView.as_view(), name='course_list'),
    path('criar/', CourseCreateView.as_view(), name='course_create'),
    path('<int:pk>/editar/', CourseUpdateView.as_view(), name='course_update'),
    path('<int:pk>/excluir/', CourseDeleteView.as_view(), name='course_delete'),
]