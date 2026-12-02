from django.db.models import Count, Q
from django.views.generic import ListView
from django.shortcuts import get_object_or_404

from .models import Course, CurriculumMatrix, CurriculumMatriz


class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'
    paginate_by = 10
    ordering = ['name'] 

    def get_queryset(self):
        qs = (
            super().get_queryset()
            .prefetch_related('coordinators')          
            .annotate(matrix_count=Count('curriculummatrix'))
        )
        search = self.request.GET.get('q', '').strip()
        if search:
            qs = qs.filter(Q(name__icontains=search))
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.request.GET.get('q', '')
        return context


class CurriculumMatrizListView(ListView):
    model = CurriculumMatriz
    template_name = 'courses/curriculummatriz_list.html'
    context_object_name = 'matrices'

    def get_queryset(self):
        self.course = get_object_or_404(Course, pk=self.kwargs['course_pk'])
        return (
            CurriculumMatrix.objects
            .filter(course=self.course)
            .prefetch_related('semester_set__subject_set')
            .order_by('-year')
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['course'] = self.course
        return context