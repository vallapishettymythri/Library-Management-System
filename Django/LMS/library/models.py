from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)
    def __str__(self):
        return self.name
class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    category = models.CharField(max_length=100)
    copies = models.IntegerField()
    available = models.IntegerField()
    def __str__(self):
        return self.title
class Borrow(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)# orm(object relational mapping-data operation)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    borrow_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.user.name} - {self.book.title}"