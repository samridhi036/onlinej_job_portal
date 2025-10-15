from django.contrib.auth.models import User
from django.db import models
from accounts.models import JobSeeker, Employer, Skill


class Category(models.Model):
    title = models.CharField(max_length=255)
    detail = models.TextField(null=True, blank=True)
    image = models.ImageField(null=True, blank=True, upload_to="categories")
    status = models.BooleanField(default=True)
    job_count = models.PositiveIntegerField(default=0)
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['display_order', 'title']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.title

class Job(models.Model):
    employer = models.ForeignKey(Employer, on_delete=models.CASCADE, default=1)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    salary = models.CharField(max_length=50)
    jobtype = models.CharField(max_length=255, choices=[('Part-Time', 'Part-Time'), ('Full-Time', 'Full-Time'),
                                                        ('Half-Time', 'Half-Time')], default='Full-Time')
    location = models.CharField(max_length=255, default='')
    joblocationtype = models.CharField(max_length=255,
                                   choices=[('Remote', 'Remote'), ('On-site', 'On-site'), ('Hybrid', 'Hybrid')],
                                   default='On-site')
    min_qualification = models.TextField()
    req_experience = models.TextField()
    required_skills = models.ManyToManyField(Skill, blank=True)
    no_of_vacancy = models.IntegerField()
    deadline = models.DateField()
    publish_date = models.DateField(auto_now=True)
    status = models.BooleanField(default=True)


    def __str__(self):
        return self.title


class Application(models.Model):
    job = models.ForeignKey(Job, on_delete=models.CASCADE)
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    resume = models.FileField(upload_to="resumes/", null=True, blank=True)
    cover_letter = models.FileField(upload_to="letter/", null=True, blank=True)
    status = models.CharField(max_length=255,
                              choices=[('Applied', 'Applied'), ('Under Review', 'Under Review'),
                                       ('Selected', 'Selected'),
                                       ('Waiting', 'Waiting'), ('Rejected', 'Rejected')])
    remarks = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.job_seeker} applied for {self.job.title}"

class SavedJob(models.Model):
    job_seeker = models.ForeignKey('accounts.JobSeeker', on_delete=models.CASCADE, related_name='saved_jobs')
    job = models.ForeignKey('Job', on_delete=models.CASCADE)
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('job_seeker', 'job')  # prevent duplicates

    def __str__(self):
        return f"{self.job_seeker.user.username} saved {self.job.title}"

