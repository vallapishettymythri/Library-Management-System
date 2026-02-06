from django.urls import path
from library import views

urlpatterns = [
    path('', views.home, name='home'),
    # Admin
    path('admin_login/', views.admin_login),
    path('admin_dashboard/', views.admin_dashboard),
    path('add_book/', views.add_book),
    path('view_books/', views.view_books),
    path('borrowed_books/', views.borrowed_books),
    # User
    path('register/', views.register),
    path('user_login/', views.user_login),
    path('user_dashboard/', views.user_dashboard),
    path('user_books/', views.user_books),
    path('borrow/<int:book_id>/', views.borrow_book),
    path('logout/', views.logout),
]