from django.db import models

class JobSeeker(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    first_name = models.CharField(max_length=255)
    middle_name = models.CharField(max_length=255, null=True, blank=True)
    last_name = models.CharField(max_length=255)
    phone = models.IntegerField(default=0)
    email = models.EmailField(max_length=255)
    location = models.CharField(max_length=255, default="")
    gender = models.CharField(max_length=255)
    dob = models.DateField()
    status = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Employer(models.Model):
    user = models.OneToOneField('auth.User', on_delete=models.CASCADE)
    full_name = models.CharField(max_length=255, default=False)
    company_name = models.CharField(max_length=255)
    company_website = models.URLField(default=None, null=True, blank=True)
    company_location = models.CharField(max_length=255)
    email = models.CharField(max_length=255, default="")
    phone = models.CharField(max_length=255, default="")
    status = models.BooleanField(default=True)

    def __str__(self):
        return self.company_name

class Experience(models.Model):
    job = models.ForeignKey('jobs.Job', on_delete=models.CASCADE)
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    remarks = models.TextField(null=True, blank=True)
    certificate = models.ImageField(null=True, blank=True, upload_to="static/images/")

    def __str__(self):
        return f"{self.job_seeker} applied for {self.job.title}"


class Qualification(models.Model):
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="qualification",  default="")
    title = models.CharField(max_length=255)
    institution = models.CharField(max_length=255)
    grade = models.FloatField()
    detail = models.TextField(null=True, blank=True)
    image = models.ImageField(null=True, blank=True, upload_to="static/images/")

    def __str__(self):
        return self.title

class Training(models.Model):
    title = models.CharField(max_length=255)
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name = "training")
    start_date = models.DateField()
    end_date = models.DateField()
    certificate = models.ImageField(null=True, blank=True, upload_to="static/images/")
    remarks = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.job_seeker} completed training in: {self.title}"

class Skill(models.Model):
    job_seeker = models.ForeignKey(JobSeeker, on_delete=models.CASCADE, related_name="skills", default="")
    name = models.CharField(max_length=50)