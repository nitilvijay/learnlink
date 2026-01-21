from django import forms
from .models import Resource, Subject, Topic


class ResourceForm(forms.ModelForm):
    """Form for adding new resources"""
    # Use string choices so they play nicely with form data; include a blank choice for 'Select'
    semester = forms.ChoiceField(
        choices=[('', 'Select Semester')] + [(str(i), f"Semester {i}") for i in range(1, 9)],
        required=True,
    )
    subject = forms.ModelChoiceField(
        queryset=Subject.objects.none(),
        required=True,
        empty_label="Select Subject"
    )
    topic = forms.ModelChoiceField(
        queryset=Topic.objects.none(),
        required=True,
        empty_label="Select Topic"
    )
    
    class Meta:
        model = Resource
        fields = ['title', 'description', 'resource_type', 'file', 'video_url', 'is_important']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # If data is present (form submission), populate subject and topic choices
        if 'semester' in self.data:
            try:
                semester_raw = self.data.get('semester')
                if semester_raw:
                    semester_id = int(semester_raw)
                    self.fields['subject'].queryset = Subject.objects.filter(semester=semester_id)
            except (ValueError, TypeError):
                pass
        
        if 'subject' in self.data:
            try:
                subject_id = int(self.data.get('subject'))
                self.fields['topic'].queryset = Topic.objects.filter(subject_id=subject_id)
            except (ValueError, TypeError):
                pass
    
    def clean(self):
        cleaned_data = super().clean()
        file = cleaned_data.get('file')
        video_url = cleaned_data.get('video_url')
        
        # Ensure at least one resource link is provided
        if not file and not video_url:
            raise forms.ValidationError("Please provide either a file upload or a video URL.")
        
        return cleaned_data
