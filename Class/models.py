from django.db import models
from django.utils import timezone

class Class_6(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject



class Class_7(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject


class Class_8(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject


class Class_9(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject


class Class_10(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject


class Class_11(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject



class Class_12(models.Model):
    CATEGORY = (
        ('Maths', 'Maths'),
        ('Physics', 'Physics'),
        ('Chemistry', 'Chemistry'),
        ('History', 'History'),
        ('Social Science', 'Social Science'),
        ('Geography', 'Geography'),
        ('Biology', 'Biology')
    )
    Subject = models.CharField(max_length=200, null=True, choices=CATEGORY)
    question = models.CharField(max_length=400, null=True)
    video_ending_code = models.CharField(max_length=400, null=True)
    description = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.Subject

class New(models.Model):
    title = models.CharField(max_length=200, null=True)
    photo = models.ImageField(upload_to='pics')
    news = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)

class Feedback(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    message = models.CharField(max_length=500)
    