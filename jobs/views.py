# import email
from django.db.models import Count, Q
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseRedirect
from django.shortcuts import render, redirect, get_object_or_404
from accounts.models import JobSeeker, Employer
from jobs.models import Job, Category, Application, SavedJob
from django.core.paginator import Paginator
from .recommendation import recommend_jobs

# jobseeker functions
def show_joblist(request):
    user = request.user
    try:
        job_seeker = JobSeeker.objects.get(user=user)
    except JobSeeker.DoesNotExist:
        job_seeker = None

    job_location_types = Job._meta.get_field('joblocationtype').choices
    job_type = Job._meta.get_field('jobtype').choices
    category = Category.objects.all()
    job_category = Category._meta.get_field('title').choices

    if job_seeker:
        jobs_list = recommend_jobs(job_seeker, top_n=20)
    else:
        jobs_queryset = Job.objects.all().order_by('-publish_date')
        jobs_list = [{'job': job, 'score': None} for job in jobs_queryset]

    # --- Pagination ---
    page_number = request.GET.get('page', 1)
    paginator = Paginator(jobs_list, 6)
    page_obj = paginator.get_page(page_number)

    context = {
        'jobs': page_obj.object_list,
        'job_location_types': job_location_types,
        'job_type': job_type,
        'category': category,
        'job_category': job_category,
        'page_obj': page_obj
    }
    return render(request, 'job_list.html', context)

@login_required
def job_detail(request, jid):
    job = get_object_or_404(Job, id=jid)
    return render(request, 'job_detail.html', {'job': job})

@login_required
def apply_jobs(request, jid):
    job = get_object_or_404(Job, id=jid)

    try:
        job_seeker = request.user.jobseeker
    except JobSeeker.DoesNotExist:
        messages.error(request, "You must be registered as a Job Seeker to apply.")
        return redirect('home')

    if request.method == 'POST':
        resume = request.FILES.get('resume')
        cover_letter = request.FILES.get('coverLetter')

        if not resume or not cover_letter:
            messages.error(request, "Please upload both resume and cover letter.")
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

        Application.objects.create(
            job=job,
            job_seeker=job_seeker,
            resume=resume,
            cover_letter=cover_letter,
        )

        messages.success(request, "Job applied successfully!")
        return redirect('job_detail', jid=jid)

    return render(request, 'apply_jobs.html', {'job': job})

@login_required
def my_applications(request):
    try:
        job_seeker = request.user.jobseeker
    except JobSeeker.DoesNotExist:
        messages.error(request, "You must be registered as a Job Seeker to view applications.")
        return redirect('home')

    applications = Application.objects.filter(job_seeker=job_seeker).select_related('job', 'job__employer')

    return render(request, 'my_applications.html', {'applications': applications})


@login_required
def save_job(request, jid):
    job = get_object_or_404(Job, id=jid)

    try:
        job_seeker = request.user.jobseeker
    except JobSeeker.DoesNotExist:
        messages.error(request, "You must be registered as a Job Seeker to save jobs.")
        return redirect('home')

    saved_job, created = SavedJob.objects.get_or_create(job_seeker=job_seeker, job=job)
    if created:
        messages.success(request, "Job saved successfully!")
    else:
        messages.info(request, "You have already saved this job.")

    return redirect('job_list')

@login_required
def my_saved_jobs(request):
    try:
        job_seeker = request.user.jobseeker
    except JobSeeker.DoesNotExist:
        messages.error(request, "You must be registered as a Job Seeker to view saved jobs.")
        return redirect('home')

    saved_jobs = SavedJob.objects.filter(job_seeker=job_seeker).select_related('job', 'job__employer').order_by('-saved_at')

    return render(request, 'saved_jobs.html', {'saved_jobs': saved_jobs})

@login_required
def remove_saved_job(request, saved_id):
    try:
        saved_job = SavedJob.objects.get(id=saved_id, job_seeker=request.user.jobseeker)
        if request.method == 'POST':
            saved_job.delete()
            messages.success(request, "Job removed from saved jobs.")
    except SavedJob.DoesNotExist:
        messages.error(request, "Saved job not found or you don’t have permission.")
    return redirect('my_saved_jobs')


# employer functions
@login_required
def post_job(request):
    if request.method == 'POST':
        job_title = request.POST['jobTitle']
        job_category = request.POST['jobCategory']
        job_type = request.POST['jobType']
        job_location = request.POST['jobLocation']
        position = request.POST['jobPosition']
        salary = request.POST['salary']
        company_name = request.POST['companyName']
        company_website = request.POST.get('companyWebsite')
        job_location_type = request.POST['jobLocationType']
        min_qualification = request.POST['minQualification']
        req_experience = request.POST['reqExperience']
        no_of_vacancy = request.POST['noOfVacancy']
        publish_date = request.POST['publishDate']
        deadline = request.POST['deadline']

        if not hasattr(request.user, 'employer'):
            employer = Employer.objects.create(
                user=request.user,
                company_name=company_name,
                company_website=company_website
            )
        else:
            employer = request.user.employer

        job = Job(
            title=job_title,
            category_id=job_category,
            jobtype=job_type,
            location=job_location,
            position=position,
            salary=salary,
            employer=employer,
            joblocationtype=job_location_type,
            min_qualification=min_qualification,
            req_experience=req_experience,
            no_of_vacancy=no_of_vacancy,
            publish_date=publish_date,
            deadline=deadline
        )
        job.save()
        messages.success(request, "Job posted successfully!")
        return redirect('post_form')

    categories = Category.objects.filter(status=True)
    job_types = Job._meta.get_field('jobtype').choices
    job_location_types = Job._meta.get_field('joblocationtype').choices
    context = {
        'categories': categories,
        'job_types': job_types,
        'job_location_types': job_location_types,
    }
    return render(request, 'employer/post_job.html', context)

@login_required
def posted_jobs(request):
    if hasattr(request.user, 'employer'):
        jobs = Job.objects.filter(employer=request.user.employer).order_by('-publish_date')
    else:
        jobs = Job.objects.none()
        messages.warning(request, "You do not have an employer profile.")

    return render(request, 'employer/posted_jobs.html', {'jobs': jobs})

@login_required
def update_job(request, jid):
    job = get_object_or_404(Job, id=jid, employer=request.user.employer)
    job_type_choices = Job._meta.get_field('jobtype').choices
    job_location_type_choices = Job._meta.get_field('joblocationtype').choices

    if request.method == 'POST':
        job.title = request.POST.get('jobTitle', job.title)
        job.position = request.POST.get('jobPosition', job.position)
        job.salary = request.POST.get('salary', job.salary)
        job.location = request.POST.get('jobLocation', job.location)
        job.jobtype = request.POST.get('jobType', job.jobtype)
        job.joblocationtype = request.POST.get('jobLocationType', job.joblocationtype)
        job.save()
        messages.success(request, "Job updated successfully!")
        return redirect('posted_jobs')

    return render(request, 'employer/update_job.html', {
        'job': job,
        'job_type_choices': job_type_choices,
        'job_location_type_choices': job_location_type_choices,
    })

@login_required
def delete_job(request, jid):
    job = get_object_or_404(Job, id=jid, employer=request.user.employer)

    if request.method == 'POST':
        job.delete()
        messages.success(request, "Job deleted successfully!")
        return redirect('posted_jobs')

    return render(request, 'employer/delete_job_confirm.html', {'job': job})

@login_required
def employer_applications(request):
    try:
        employer = request.user.employer
    except Employer.DoesNotExist:
        messages.error(request, "You must be registered as an Employer to view applications.")
        return redirect('account/employer/')

    applications = Application.objects.filter(job__employer=employer).select_related('job_seeker', 'job_seeker__user')

    status_choices = Application._meta.get_field('status').choices
    return render(request, 'employer/applications.html', {
        'applications': applications,
        'status_choices': status_choices
    })

@login_required
def update_application_status(request, app_id, status):
    application = get_object_or_404(Application, id=app_id, job__employer=request.user.employer)
    application.status = status
    application.save()
    messages.success(request, f"Application marked as {status}.")
    return redirect('employer_applications')


@login_required
def recommended_jobs(request):
    if not hasattr(request.user, "jobseeker"):
        messages.error(request, "You must be logged in as a job seeker to see recommendations.")
        return redirect("login")

    job_seeker = request.user.jobseeker
    recommendations = recommend_jobs(job_seeker, top_n=20)

    context = {
        "jobs": recommendations,
        "title": "Recommended Jobs for You",
    }
    return render(request, "job_list.html", context)
