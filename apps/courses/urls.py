from django.urls import path

from apps.students import views
from .views import CourseListView, CurriculumMatrizListView

app_name = 'courses'

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('novo/', views.CourseCreateView.as_view(), name='course_create'),
    path('<int:pk>/editar/', views.CourseUpdateView.as_view(), name='course_update'),
    path('<int:pk>/excluir/', views.CourseDeleteView.as_view(), name='course_delete'),
]