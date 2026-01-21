from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib import messages
from .models import Subject, Topic, Resource
from .forms import ResourceForm


def home(request):
    """Home page view"""
    return render(request, 'learnlink/home.html')


def view_resources(request):
    """View resources page with filters"""
    # provide semester objects expected by templates: {id, name}
    semesters = [{'id': i, 'name': f'Semester {i}'} for i in range(1, 9)]
    subjects = []
    topics = []
    resources = []
    
    # Get filter parameters
    semester_id = request.GET.get('semester')
    subject_id = request.GET.get('subject')
    topic_id = request.GET.get('topic') 
    resource_type = request.GET.get('resource_type')
    search_query = request.GET.get('search')
    sort_by = request.GET.get('sort_by', '-upload_date')
    
    # Load subjects if semester is selected (Subject.semester is an IntegerField)
    if semester_id:
        try:
            sem_int = int(semester_id)
            subjects = Subject.objects.filter(semester=sem_int)
        except (ValueError, TypeError):
            subjects = []
    
    # Load topics if subject is selected
    if subject_id:
        topics = Topic.objects.filter(subject_id=subject_id)
    
    # Load resources if topic is selected
    if topic_id:
        resources = Resource.objects.filter(topic_id=topic_id)
        
        # Apply resource type filter
        if resource_type:
            resources = resources.filter(resource_type=resource_type)
        
        # Apply search filter
        if search_query:
            resources = resources.filter(title__icontains=search_query)
        
        # Apply sorting
        if sort_by == 'rating':
            resources = resources.order_by('-rating', '-upload_date')
        elif sort_by == '-upload_date':
            resources = resources.order_by('-upload_date')
    
    context = {
        'semesters': semesters,
        'subjects': subjects,
        'topics': topics,
        'resources': resources,
        'selected_semester': semester_id,
        'selected_subject': subject_id,
        'selected_topic': topic_id,
        'selected_resource_type': resource_type,
        'search_query': search_query,
        'sort_by': sort_by,
        'resource_types': Resource.RESOURCE_TYPES,
    }
    
    return render(request, 'learnlink/view_resources.html', context)


def add_resource(request):
    """Add resource page"""
    if request.method == 'POST':
        form = ResourceForm(request.POST, request.FILES)
        if form.is_valid():
            resource = form.save(commit=False)
            # Set the topic from the form
            resource.topic = form.cleaned_data['topic']
            # Set uploaded_by to current user if authenticated
            if request.user.is_authenticated:
                resource.uploaded_by = request.user
            resource.save()
            messages.success(request, 'Resource added successfully!')
            return redirect('add_resource')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ResourceForm()
    
    context = {
        'form': form,
        'semesters': [{'id': i, 'name': f'Semester {i}'} for i in range(1, 9)],
    }
    
    return render(request, 'learnlink/add_resource.html', context)


# AJAX views for dynamic dropdowns
def load_subjects(request):
    """Load subjects based on semester selection"""
    semester_id = request.GET.get('semester_id')
    # Subject.semester is stored as integer
    try:
        sem_int = int(semester_id)
        subjects = Subject.objects.filter(semester=sem_int).values('id', 'name', 'code')
    except (ValueError, TypeError):
        subjects = Subject.objects.none().values('id', 'name', 'code')
    return JsonResponse(list(subjects), safe=False)


def load_topics(request):
    """Load topics based on subject selection"""
    subject_id = request.GET.get('subject_id')
    topics = Topic.objects.filter(subject_id=subject_id).values('id', 'name')
    return JsonResponse(list(topics), safe=False)
