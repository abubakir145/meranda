from django.urls import path
from .views import home,contact,categories,blog,about


urlpatterns = [
    path('', home, name='home'),
    path('contact/', contact, name='contact'),
    path('categories/', categories, name='categories'),
    path('blog/', blog, name='blog'),
    path('about/', about, name='about'),
]