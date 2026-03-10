from django import forms
from django.contrib.auth.models import User
from .models import Quiz, Question, Option


class BaseStyledForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for name, field in self.fields.items():

            # Checkbox styling
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({
                    "class": "h-4 w-4 text-blue-600 bg-gray-700 border-gray-600 rounded focus:ring-blue-500"
                })
            else:
                field.widget.attrs.update({
                    "class": "w-full px-4 py-2 rounded-lg bg-gray-700 text-white border border-gray-600 focus:outline-none focus:ring-2 focus:ring-blue-500"
                })


# 🔹 Create User (WITH PASSWORD)
class UserCreateForm(BaseStyledForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={"placeholder": "Enter password"}),
        required=True
    )

    class Meta:
        model = User
        fields = ["username", "email", "password", "is_staff"]


# 🔹 Update User (NO PASSWORD)
class UserUpdateForm(BaseStyledForm):
    class Meta:
        model = User
        fields = ["username", "email", "is_staff"]


class QuizForm(BaseStyledForm):
    class Meta:
        model = Quiz
        fields = "__all__"


class QuestionForm(BaseStyledForm):
    class Meta:
        model = Question
        fields = "__all__"


class OptionForm(BaseStyledForm):
    class Meta:
        model = Option
        fields = "__all__"