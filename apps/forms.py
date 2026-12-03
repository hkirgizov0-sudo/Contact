from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.forms import ModelForm, CharField, Form
from .models import Contact


class UserModelForm(ModelForm):
    confirm_password = CharField(max_length=55)
    class Meta:
        model = User
        fields =  'username','email',  'password','confirm_password'

    def clean_username(self):
        username=self.cleaned_data.get('username')
        query=User.objects.filter(username=username)
        if query.exists():
            raise ValidationError("Username already exists")
        return username


    def clean_confirm_password(self):
        password=self.data.get('password')
        confirm_password=self.cleaned_data.get('confirm_password')
        if password != confirm_password:
            raise ValidationError("Passwords don't match")

        del self.cleaned_data['confirm_password']

    def clean_password(self):
        password=self.cleaned_data.get('password')
        return make_password(password)

class LoginForm(Form):
    username = CharField(max_length=50)
    password = CharField(max_length=55)

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        query = User.objects.filter(username=username)

        if not query.exists():
            raise ValidationError("Password or username incorrect")

        user = query.first()

        if not check_password(password, user.password):
            raise ValidationError("Password or username incorrect")

        self.user = user
        return self.cleaned_data





class ContactModelForm(ModelForm):
    class Meta:
        model = Contact
        fields = ('full_name', 'phone', 'email', 'address')