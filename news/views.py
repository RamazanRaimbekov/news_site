from django.conf import settings
from django.contrib import messages
from django.contrib.auth import login, logout
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

from rest_framework import generics
from .serializers import BlogSerializer, CommentSerializer, AdvSerializer

from .forms import LoginForm, RegisterForm, ProfileUpdateForm
from .models import Blog, Subscribe, Comment, Contact, Adv, BlogIndex4


def index(request):
    blogs = Blog.objects.all()[:4]

# email
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()

        if email:
            obj, created = Subscribe.objects.get_or_create(email=email)

            if created:
                try:
                    send_mail(
                        subject='Welcome to Blog',
                        message='Congratulations! You have successfully subscribed to our blog.',
                        from_email=settings.EMAIL_HOST_USER,
                        recipient_list=[email],
                        fail_silently=False,
                    )
                    messages.success(request, 'Obuna bo‘ldingiz! Emailingizni tekshiring.')
                except Exception as e:
                    print('Email error:', e)
                    messages.error(request, 'Obuna saqlandi, lekin email yuborib bo‘lmadi.')
            else:
                messages.info(request, 'Bu email allaqachon obuna bo‘lgan.')
        return redirect('index')




    ad = Adv.objects.filter(position='index_1', is_active=True).first()
    ctx = {'blogs': blogs,
           'ad': ad,
    }
    return render(request, 'index.html', ctx)




def index_2(request):
    return render(request, 'index-2.html')

def index_3(request):
    return render(request, 'index-3.html')

def index_4(request):
    ad2 = Adv.objects.filter(position='index_4', is_active=True).first()

    blogIndex4 = BlogIndex4.objects.all()[:4]

    ctx = {'blogIndex4': blogIndex4,
           'ad2': ad2,
           }


    return render(request, 'index-4.html', ctx)

def index_5(request):
    return render(request, 'index-5.html')

def index_6(request):
    return render(request, 'index-6.html')

def index_7(request):
    return render(request, 'index-7.html')

def index_8(request):
    return render(request, 'index-8.html')

def index_9(request):
    return render(request, 'index-9.html')

def index_10(request):
    return render(request, 'index-10.html')

def index_11(request):
    return render(request, 'index-11.html')

def index_12(request):
    return render(request, 'index-12.html')

def about_us(request):
    return render(request, 'about-us.html')

def archived(request):

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()

        if email:
            obj, created = Subscribe.objects.get_or_create(email=email)

            if created:
                try:
                    send_mail(
                        subject='Welcome to Blog',
                        message='Congratulations! You have successfully subscribed to our blog.',
                        from_email=settings.EMAIL_HOST_USER,
                        recipient_list=[email],
                        fail_silently=False,
                    )
                    messages.success(request, 'Obuna bo‘ldingiz! Emailingizni tekshiring.')
                except Exception as e:
                    print('Email error:', e)
                    messages.error(request, 'Obuna saqlandi, lekin email yuborib bo‘lmadi.')
            else:
                messages.info(request, 'Bu email allaqachon obuna bo‘lgan.')
        return redirect('archived')


    return render(request, 'archived.html')

def author(request):

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()

        if email:
            obj, created = Subscribe.objects.get_or_create(email=email)

            if created:
                try:
                    send_mail(
                        subject='Welcome to Blog',
                        message='Congratulations! You have successfully subscribed to our blog.',
                        from_email=settings.EMAIL_HOST_USER,
                        recipient_list=[email],
                        fail_silently=False,
                    )
                    messages.success(request, 'Obuna bo‘ldingiz! Emailingizni tekshiring.')
                except Exception as e:
                    print('Email error:', e)
                    messages.error(request, 'Obuna saqlandi, lekin email yuborib bo‘lmadi.')
            else:
                messages.info(request, 'Bu email allaqachon obuna bo‘lgan.')
        return redirect('author')

    return render(request, 'author.html')

def blog_details_1(request):
    return render(request, 'blog-details-1.html')

def blog_details_2(request):
    return render(request, 'blog-details-2.html')

def contact(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if request.user.is_authenticated:
            if not full_name:
                full_name = request.user.get_full_name() or request.user.username
            if not email:
                email = request.user.email

        if full_name and email and message_text:
            Contact.objects.create(
                user=request.user if request.user.is_authenticated else None,
                full_name=full_name,
                email=email,
                subject=subject,
                message=message_text,
            )
            messages.success(request, "Xabaringiz muvaffaqiyatli yuborildi!")
        else:
            messages.error(request, "Iltimos, barcha majburiy maydonlarni to'ldiring.")
        return redirect('contact')
    
    return render(request, 'contact.html')




# registr

def register_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}! Ro'yxatdan muvaffaqiyatli o'tdingiz.")
            return redirect('index')
        messages.error(request, "Ma'lumotlarni tekshirib, qaytadan urinib ko'ring.")
    else:
        form = RegisterForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('index')

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Xush kelibsiz, {user.username}!")
            next_url = request.GET.get('next') or request.POST.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('index')
        messages.error(request, "Foydalanuvchi nomi yoki parol noto'g'ri.")
    else:
        form = LoginForm()

    return render(request, 'login.html', {'form': form})


def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        messages.info(request, "Tizimdan muvaffaqiyatli chiqdingiz.")
    return redirect('index')


# profile
@login_required
def profile_view(request):
    if request.method == 'POST':
        form = ProfileUpdateForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Profil ma'lumotlari yangilandi!")
            return redirect('profile')
        messages.error(request, "Ma'lumotlarni tekshirib qayta urinib ko'ring.")
    else:
        form = ProfileUpdateForm(instance=request.user)

    user_comments = Comment.objects.filter(user=request.user)
    return render(request, 'profile.html', {
        'form': form,
        'user_comments': user_comments,
    })

# comment
def _handle_blog_comment(request, page_name, redirect_name):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if request.user.is_authenticated:
            if not full_name:
                full_name = request.user.get_full_name() or request.user.username
            if not email:
                email = request.user.email

        if full_name and email and message_text:
            Comment.objects.create(
                user=request.user if request.user.is_authenticated else None,
                full_name=full_name,
                email=email,
                subject=subject,
                message=message_text,
                page=page_name,
            )
            messages.success(request, "Izohingiz muvaffaqiyatli saqlandi!")
        else:
            messages.error(request, "Iltimos, ism, email va xabar maydonlarini to'ldiring.")
        return redirect(redirect_name)

    comments = Comment.objects.filter(page=page_name)
    return render(request, f'{page_name}.html', {'comments': comments})

def blog_details_1(request):
    return _handle_blog_comment(request, 'blog-details-1', 'blog_details_1')

def blog_details_2(request):
    return _handle_blog_comment(request, 'blog-details-2', 'blog_details_2')


# rest api

class BlogListAPIView(generics.ListAPIView):
    queryset = Blog.objects.all()
    serializer_class = BlogSerializer


class CommentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer


class AdvListAPIView(generics.ListAPIView):
    queryset = Adv.objects.all()
    serializer_class = AdvSerializer

