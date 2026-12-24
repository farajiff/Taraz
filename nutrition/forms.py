from django import forms


class FoodEntryForm(forms.Form):

    food_name = forms.CharField(
        max_length=100,
        error_messages={
            'required': 'لطفاً نام غذا را وارد کنید.',
        }
    )

    food_unit = forms.ChoiceField(
        choices=[
            ('gram', 'گرم'),
            ('number', 'عدد'),
            ('cup', 'پیمانه'),
            ('glass', 'لیوان'),
            ('tablespoon', 'قاشق غذاخوری'),
            ('teaspoon', 'قاشق چای‌خوری'),
        ],
        error_messages={
            'required': 'لطفاً واحد اندازه‌گیری را انتخاب کنید.',
        }
    )

    amount = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        error_messages={
            'required': 'لطفاً مقدار غذا را وارد کنید.',
        }
    )

    calories = forms.DecimalField(
        max_digits=8,
        decimal_places=2,
        error_messages={
            'required': 'لطفاً کالری را وارد کنید.',
        }
    )

    protein = forms.DecimalField(
        max_digits=7,
        decimal_places=2,
        error_messages={
            'required': 'لطفاً مقدار پروتئین را وارد کنید.',
        }
    )

    carbs = forms.DecimalField(
        max_digits=7,
        decimal_places=2,
        error_messages={
            'required': 'لطفاً مقدار کربوهیدرات را وارد کنید.',
        }
    )

    fat = forms.DecimalField(
        max_digits=7,
        decimal_places=2,
        error_messages={
            'required': 'لطفاً مقدار چربی را وارد کنید.',
        }
    )