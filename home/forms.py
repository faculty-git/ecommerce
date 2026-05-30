from django import forms
from django.core.validators import RegexValidator,FileExtensionValidator
class SimpleForm(forms.Form):
    '''Now describe your form here'''
    firstName = forms.CharField(
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z]{3,12}$',
                message="FirstName can not allow numbers only letters min 3 to 12 char",
                code="first_name_error"
            )
        ],
        widget= forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'e.g John'
        })
    )
    lastName = forms.CharField(
        widget= forms.TextInput(attrs={
            'class':'form-control',
            'placeholder':'e.g Doe'
        })
    )
    city_option = [
        ('','----Choose a City----'),
        ('Kolkata','Kolkata'),
        ('Chennai','Chennai'),
        ('Mumbai','Mumbai')
    ]
    gender_options = [
        ('Male','Male'),
        ('Female','Female'),
        ('Others','Transgender')
    ]
    gender = forms.ChoiceField(
        choices=gender_options,
        widget=forms.RadioSelect
    )
    city = forms.ChoiceField(
        choices=city_option,
        widget=forms.Select
    )
    address = forms.CharField(
        widget=forms.Textarea(attrs={
            'class':'form-control',
            'placeholder':'Address',
            'rows':10,
            'cols':30
        })
    )
    #Adding a file upload controls so that user can upload file.
    file = forms.FileField(validators=[
        FileExtensionValidator(allowed_extensions=['png','jpg','jpeg'])
    ])