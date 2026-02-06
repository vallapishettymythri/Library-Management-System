from django.shortcuts import render, redirect
from .models import User, Book, Borrow
from django.contrib import messages

#  HOME 
def home(request):
    return render(request, "home.html")

#  ADMIN LOGIN 
def admin_login(request):
    if request.method == "POST":
        if request.POST['username'] == "admin" and request.POST['password'] == "admin123":
            request.session['admin'] = True
            return redirect('/admin_dashboard/')
        else:
            messages.error(request, "Invalid Admin Credentials")
    return render(request, "admin_login.html")

#  ADMIN DASHBOARD 
def admin_dashboard(request):
    if not request.session.get('admin'):
        return redirect('/admin_login/')
    return render(request, "admin_dashboard.html")

# ADD BOOK 
def add_book(request):
    if not request.session.get('admin'):
        return redirect('/admin_login/')

    if request.method == "POST":
        Book.objects.create(
            title=request.POST['title'],
            author=request.POST['author'],
            category=request.POST['category'],
            copies=int(request.POST['copies']),
            available=int(request.POST['copies'])
        )
        messages.success(request, "Book Added Successfully")
        return redirect('/view_books/')
    return render(request, "add_book.html")

#  VIEW BOOKS 
def view_books(request):
    if not request.session.get('admin'):
        return redirect('/admin_login/')
    books = Book.objects.all()
    return render(request, "view_books.html", {"books": books})

#  BORROWED BOOKS (ADMIN) ----------------
def borrowed_books(request):
    if not request.session.get('admin'):
        return redirect('/admin_login/')
    data = Borrow.objects.all()
    return render(request, "borrowed_books.html", {"data": data})

# ---------------- USER REGISTER ----------------
def register(request):
    if request.method == "POST":
        User.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            password=request.POST['password']
        )
        messages.success(request, "Registration Successful")
        return redirect('/user_login/')
    return render(request, "register.html")

# ---------------- USER LOGIN ----------------
def user_login(request):
    if request.method == "POST":
        try:
            user = User.objects.get(
                email=request.POST['email'],
                password=request.POST['password']
            )
            request.session['user'] = user.id
            return redirect('/user_dashboard/')
        except:
            messages.error(request, "Invalid Credentials")
    return render(request, "user_login.html")

# ---------------- USER DASHBOARD ----------------
def user_dashboard(request):
    if not request.session.get('user'):
        return redirect('/user_login/')
    return render(request, "user_dashboard.html")

# ---------------- USER VIEW BOOKS ----------------
def user_books(request):
    if not request.session.get('user'):
        return redirect('/user_login/')
    books = Book.objects.filter(available__gt=0)
    return render(request, "user_books.html", {"books": books})

# ---------------- BORROW BOOK ----------------
def borrow_book(request, book_id):
    if not request.session.get('user'):
        return redirect('/user_login/')

    book = Book.objects.get(id=book_id)
    user = User.objects.get(id=request.session['user'])

    if book.available > 0:
        Borrow.objects.create(user=user, book=book)
        book.available -= 1
        book.save()
        messages.success(request, "Book Borrowed Successfully")
    else:
        messages.error(request, "Book Not Available")

    return redirect('/user_books/')

# ---------------- LOGOUT ----------------
def logout(request):
    request.session.flush() # logouting from active user(admin / user)
    return redirect('/') # flush method using clearing cache