from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from .models import Project


def home(request):
    return render(request, 'portfolio/home.html', {'featured': Project.objects.filter(featured=True)})


def projects(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')
    items = Project.objects.all()
    if query:
        items = items.filter(Q(title__icontains=query) | Q(summary__icontains=query))
    if category:
        items = items.filter(category=category)
    categories = Project.objects.order_by('category').values_list('category', flat=True).distinct()
    return render(request, 'portfolio/projects.html', {'projects': items, 'query': query, 'category': category, 'categories': categories})


def detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'portfolio/detail.html', {'project': project})


def about(request):
    return render(request, 'portfolio/about.html')


def skills(request):
    return render(request, 'portfolio/skills.html')


def resume(request):
    return render(request, 'portfolio/resume.html')


def contact(request):
    return render(request, 'portfolio/contact.html')


def health(request):
    return JsonResponse({'status': 'ok'})
