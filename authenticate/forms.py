from django.core.exceptions import ValidationError
from django.forms import Form
from django.forms.fields import CharField

from authenticate.models import User


class LoginForm(Form):
    country_code = CharField(max_length=5)
    phone_number = CharField(max_length=255)
    password = CharField(max_length=255)
    def clean(self):
        phone_number = self.cleaned_data.get('phone_number')
        country_code = self.cleaned_data.get('country_code')
        password = self.cleaned_data.get('password')
        query = User.objects.filter(country_code=country_code, phone_number=phone_number)
        if query.exists():
            user = query.first()
            if user.check_password(password , user.password):
                self.user = user
            else:
                raise ValidationError('password or phone number is incorrect')
        else:
            raise ValidationError('not found account')




