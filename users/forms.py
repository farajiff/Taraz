from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password

class LoginForm(forms.Form):

    username = forms.CharField(
        error_messages={
            'required': 'لطفاً نام کاربری یا ایمیل را وارد کنید.'
        }
    )
    password = forms.CharField(
        widget=forms.PasswordInput,
        error_messages={
            'required': 'لطفاً رمز عبور را وارد کنید.'
        }
    )

class UserRegisterForm(forms.Form):
    username= forms.CharField(max_length=100,
        widget=forms.TextInput(attrs={
            'class':'form-control',  'placeholder':"نام کاربری دلخواه"
        }),
        error_messages = {
            'required': 'لطفاً نام کاربری را وارد کنید.'
        }
        )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@gmail.com'
        }),
        error_messages={
            'required': 'لطفاً آدرس ایمیل را وارد کنید.',
            'invalid': 'لطفاً یک آدرس ایمیل معتبر وارد کنید.'
        }
        )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'رمز عبور خود را وارد کنید'
        }),
        error_messages={
            'required': 'لطفاً رمز عبور را وارد کنید.'
        }
    )
    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('این نام کاربری قبلاً ثبت شده است.')

        return username

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('این ایمیل قبلاً ثبت شده است.')

        return email

    def clean_password(self):
        password = self.cleaned_data['password']

        if len(password) < 8:
            raise forms.ValidationError(
                'رمز عبور باید حداقل ۸ کاراکتر داشته باشد.'
            )

        return password

from django import forms


class UserProfileForm(forms.Form):

    first_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام'
        }),
        error_messages={
            'required': 'لطفاً نام را وارد کنید.',
        }
    )

    last_name = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'نام خانوادگی'
        }),
        error_messages={
            'required': 'لطفاً نام خانوادگی را وارد کنید.',
        }
    )

    age = forms.IntegerField(
        min_value=18,
        max_value=100,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'سن'
        }),
        error_messages={
            'required': 'لطفاً سن را وارد کنید.',
            'min_value': 'سن باید حداقل ۱۸ سال باشد.',
            'max_value': 'سن نمی‌تواند بیشتر از ۱۰۰ سال باشد.',
        }
    )

    gender = forms.ChoiceField(
        choices=[
            ('male', 'مرد'),
            ('female', 'زن'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        error_messages={
            'required': 'لطفاً جنسیت را انتخاب کنید.',
        }
    )

    height = forms.IntegerField(
        min_value=100,
        max_value=250,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': 'قد به سانتی‌متر'
        }),
        error_messages={
            'required': 'لطفاً قد را وارد کنید.',
            'min_value': 'قد باید حداقل ۱۰۰ سانتی‌متر باشد.',
            'max_value': 'قد نمی‌تواند بیشتر از ۲۵۰ سانتی‌متر باشد.',
        }
    )

    weight = forms.DecimalField(
        min_value=30,
        max_value=300,
        max_digits=5,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.01',
            'placeholder': 'وزن فعلی'
        }),
        error_messages={
            'required': 'لطفاً وزن را وارد کنید.',
            'min_value': 'وزن باید حداقل ۳۰ کیلوگرم باشد.',
            'max_value': 'وزن نمی‌تواند بیشتر از ۳۰۰ کیلوگرم باشد.',
        }
    )

    target_weight = forms.DecimalField(
        min_value=30,
        max_value=300,
        max_digits=5,
        decimal_places=2,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'step': '0.01',
            'placeholder': 'وزن هدف'
        }),
        error_messages={
            'required': 'لطفاً وزن هدف را وارد کنید.',
            'min_value': 'وزن هدف باید حداقل ۳۰ کیلوگرم باشد.',
            'max_value': 'وزن هدف نمی‌تواند بیشتر از ۳۰۰ کیلوگرم باشد.',
        }
    )

    goal = forms.ChoiceField(
        choices=[
            ('lose', 'کاهش وزن'),
            ('maintain', 'حفظ وزن'),
            ('gain', 'افزایش وزن'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        error_messages={
            'required': 'لطفاً هدف خود را انتخاب کنید.',
        }
    )

    activity = forms.ChoiceField(
        choices=[
            ('sedentary', 'کم‌تحرک'),
            ('light', 'فعالیت سبک'),
            ('moderate', 'فعالیت متوسط'),
            ('active', 'فعالیت زیاد'),
        ],
        widget=forms.Select(attrs={
            'class': 'form-select'
        }),
        error_messages={
            'required': 'لطفاً میزان فعالیت خود را انتخاب کنید.',
        }
    )

    def clean(self):
        cleaned_data = super().clean()

        weight = cleaned_data.get('weight')
        target_weight = cleaned_data.get('target_weight')
        goal = cleaned_data.get('goal')

        if weight is not None and target_weight is not None:

            if goal == 'lose' and target_weight >= weight:
                self.add_error(
                    'target_weight',
                    'برای کاهش وزن، وزن هدف باید کمتر از وزن فعلی باشد.'
                )

            elif goal == 'gain' and target_weight <= weight:
                self.add_error(
                    'target_weight',
                    'برای افزایش وزن، وزن هدف باید بیشتر از وزن فعلی باشد.'
                )

            elif goal == 'maintain' and target_weight != weight:
                self.add_error(
                    'target_weight',
                    'برای حفظ وزن، وزن هدف باید با وزن فعلی برابر باشد.'
                )

        return cleaned_data