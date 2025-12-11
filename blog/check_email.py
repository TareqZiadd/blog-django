"""
ملف اختبار البريد الإلكتروني
"""

from django import forms
from django.core.mail import send_mail
from django.conf import settings


class TestEmailForm(forms.Form):
    """نموذج اختبار إرسال البريد"""
    recipient_email = forms.EmailField(
        label='بريد المستقبل',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'example@gmail.com'
        })
    )
    subject = forms.CharField(
        max_length=200,
        label='موضوع الرسالة',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'أدخل موضوع الرسالة'
        })
    )
    message = forms.CharField(
        label='محتوى الرسالة',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'اكتب الرسالة هنا',
            'rows': 6
        })
    )


def test_email():
    """دالة اختبار البريد الإلكتروني من Terminal"""
    try:
        sent = send_mail(
            subject='اختبار البريد من Django',
            message='هذه رسالة اختبار من Django',
            from_email=settings.EMAIL_HOST_USER,
            recipient_list=['your_email@gmail.com'],  # غير هذا ببريدك
            fail_silently=False,
        )
        
        if sent:
            print("✓ تم إرسال الرسالة بنجاح!")
            return True
        
    except Exception as e:
        print(f"✗ خطأ في الإرسال: {str(e)}")
        return False
