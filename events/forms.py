from django import forms


from .models import Event
from registrations.models import Registration


class EventForm(forms.ModelForm):
    class Meta:
        model = Event
        fields = [
            "title",
            "description",
            "category",
            "start_datetime",
            "end_datetime",
            "venue",
            "capacity",
        ]

        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control"}),
            "description": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                }
            ),
            "category": forms.Select(attrs={"class": "form-select"}),
            "start_datetime": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                }
            ),
            "end_datetime": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "type": "datetime-local",
                }
            ),
            "venue": forms.TextInput(attrs={"class": "form-control"}),
            "capacity": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 1,
                }
            ),
        }

    def clean_capacity(self):
        capacity = self.cleaned_data["capacity"]

        if self.instance and self.instance.pk:
            confirmed_count = Registration.objects.filter(
                event=self.instance,
                status=Registration.Status.CONFIRMED,
            ).count()

            if capacity < confirmed_count:
                raise forms.ValidationError(
                    f"Capacity cannot be lower than the "
                    f"current number of confirmed participants "
                    f"({confirmed_count})."
                )

        return capacity
