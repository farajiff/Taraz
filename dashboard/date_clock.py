import jdatetime

def today_date(request):
    today = jdatetime.date.today()

    days = [
        'شنبه', 'یکشنبه' , 'دوشنبه', 'سه‌شنبه', 'چهارشنبه',
        'پنجشنبه', 'جمعه'
    ]

    months = [
        'فروردین', 'اردیبهشت', 'خرداد',
        'تیر', 'مرداد', 'شهریور',
        'مهر', 'آبان', 'آذر',
        'دی', 'بهمن', 'اسفند'
    ]

    date_text = (
        f"{days[today.weekday()]} "
        f"{today.day} {months[today.month - 1]} {today.year}"
    )

    persian_digits = str.maketrans('0123456789', '۰۱۲۳۴۵۶۷۸۹')
    date_text = date_text.translate(persian_digits)

    return {'today_date': date_text}