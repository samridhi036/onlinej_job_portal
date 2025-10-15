import json
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages, auth
from accounts.models import JobSeeker, Employer, Qualification, Skill, Training, Experience
from jobs.models import Category, Job, Application

def show_home(request):
    categories = Category.objects.filter(status=True)[:4]
    featured_jobs = Job.objects.filter().order_by('-publish_date')[:6]
    return render(request, 'index.html', {'categories': categories, 'featured_jobs': featured_jobs})

def contact_us(request):
    return render(request, 'contact.html')

def about_us(request):
    return render(request, 'aboutus.html')

def show_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = auth.authenticate(request, username=username, password=password)

        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.error(request, 'Username OR password is incorrect')
            return redirect('login')

    return render(request, 'login.html')

@login_required
def logout(request):
    auth.logout(request)
    return redirect('/')

def reset_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email not found in our records.")
            return redirect("reset_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("reset_password")

        user.password = make_password(new_password)
        user.save()
        messages.success(request, "Password reset successful. You can now log in.")
        return redirect("login")

    return render(request, "reset_password.html")

def show_register(request):
    if request.method == 'POST':
        first_name = request.POST['firstName']
        middle_name = request.POST['middleName']
        last_name = request.POST['lastName']
        phone = request.POST['phone']
        gender = request.POST['gender']
        dob = request.POST['dob']

        full_name = f'{first_name} {middle_name} {last_name}'
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirmPassword']
        role = 'jobseeker'

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = f'{first_name} {middle_name}'  # Assuming first name is the first part of the name
        user.last_name = f'{last_name}'  # Remaining parts as last name
        user.save()

        jobseeker = JobSeeker(user=user, first_name=first_name, last_name=last_name,
                              phone=phone, gender=gender, dob=dob, email=email)
        jobseeker.save()

        login(request, user)
        return redirect('/')

    return render(request, 'register.html')

@login_required
def profile_view(request):
    job_seeker = get_object_or_404(JobSeeker, user=request.user)

    if request.method == "POST":
        # Update basic info
        job_seeker.first_name = request.POST.get("first_name", job_seeker.first_name)
        job_seeker.middle_name = request.POST.get("middle_name", job_seeker.middle_name)
        job_seeker.last_name = request.POST.get("last_name", job_seeker.last_name)
        job_seeker.gender = request.POST.get("gender", job_seeker.gender)
        job_seeker.dob = request.POST.get("dob", job_seeker.dob)
        job_seeker.phone = request.POST.get("phone", job_seeker.phone)
        job_seeker.email = request.POST.get("email", job_seeker.email)
        job_seeker.location = request.POST.get("location", job_seeker.location)
        job_seeker.status = True if request.POST.get("status") == "Active" else False
        job_seeker.save()

        # --- Experiences ---
        titles = request.POST.getlist("exp_title[]")
        companies = request.POST.getlist("exp_company[]")
        starts = request.POST.getlist("exp_start[]")
        ends = request.POST.getlist("exp_end[]")
        remarks_list = request.POST.getlist("exp_remarks[]")

        for t, c, s, e, r in zip(titles, companies, starts, ends, remarks_list):
            if t.strip():
                exp_obj, created = Experience.objects.get_or_create(
                    job_seeker=job_seeker,
                    job_title=t.strip(),
                    company=c.strip(),
                    defaults={
                        'start_date': s.strip(),
                        'end_date': e.strip() if e.strip() else None,
                        'remarks': r.strip()
                    }
                )
                if not created:
                    # Update existing
                    exp_obj.start_date = s.strip()
                    exp_obj.end_date = e.strip() if e.strip() else None
                    exp_obj.remarks = r.strip()
                    exp_obj.save()

        # --- Trainings ---
        t_titles = request.POST.getlist("training_title[]")
        t_starts = request.POST.getlist("training_start[]")
        t_ends = request.POST.getlist("training_end[]")
        t_remarks = request.POST.getlist("training_remarks[]")

        for tt, ts, te, tr in zip(t_titles, t_starts, t_ends, t_remarks):
            if tt.strip():
                tr_obj, created = Training.objects.get_or_create(
                    job_seeker=job_seeker,
                    title=tt.strip(),
                    defaults={
                        'start_date': ts.strip(),
                        'end_date': te.strip() if te.strip() else None,
                        'remarks': tr.strip()
                    }
                )
                if not created:
                    tr_obj.start_date = ts.strip()
                    tr_obj.end_date = te.strip() if te.strip() else None
                    tr_obj.remarks = tr.strip()
                    tr_obj.save()

        # --- Skills ---
        skill_names = request.POST.getlist("skills[]")
        for name in skill_names:
            if name.strip():
                skill_obj, _ = Skill.objects.get_or_create(name=name.strip())
                job_seeker.skills.add(skill_obj)  # preserves existing

        # --- Qualifications ---
        q_titles = request.POST.getlist("qual_title[]")
        q_insts = request.POST.getlist("qual_institution[]")
        q_grades = request.POST.getlist("qual_grade[]")
        q_details = request.POST.getlist("qual_detail[]")

        for qt, qi, qg, qd in zip(q_titles, q_insts, q_grades, q_details):
            if qt.strip():
                qual_obj, created = Qualification.objects.get_or_create(
                    job_seeker=job_seeker,
                    title=qt.strip(),
                    institution=qi.strip(),
                    defaults={
                        'grade': qg.strip(),
                        'detail': qd.strip()
                    }
                )
                if not created:
                    qual_obj.grade = qg.strip()
                    qual_obj.detail = qd.strip()
                    qual_obj.save()

        messages.success(request, "Profile updated successfully!")
        return redirect("profile")

    # GET request
    experiences = job_seeker.experience_set.all()
    trainings = job_seeker.training.all()
    qualifications = job_seeker.qualification.all()
    skills = job_seeker.skills.all()

    context = {
        "job_seeker": job_seeker,
        "experiences": experiences,
        "trainings": trainings,
        "qualifications": qualifications,
        "skills": skills,
    }
    return render(request, "profile.html", context)




# employer
def emp_register(request):
    if request.method == 'POST':
        first_name = request.POST['firstName']
        last_name = request.POST['lastName']
        company_name = request.POST['companyName']
        company_location = request.POST['companyLocation']
        email = request.POST['email']
        phone = request.POST['phone']

        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirmPassword']

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect('employer_register')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = first_name
        user.last_name = last_name
        user.save()

        employer = Employer(
            user=user,
            company_name=company_name,
            company_location=company_location,
            email=email,
            phone=phone
        )
        employer.save()

        login(request, user)
        return redirect('emp_dashboard')  # Or your dashboard view

    return render(request, 'employer/register.html')

def emp_login(request):
    if request.method == "POST":
        identifier = request.POST.get('email')
        password = request.POST.get('password')

        user = None

        user = authenticate(request, username=identifier, password=password)

        if user is None:
            try:
                matched_user = User.objects.get(email=identifier)
                user = authenticate(request, username=matched_user.username, password=password)
            except User.DoesNotExist:
                user = None

        if user is not None:
            if hasattr(user, 'employer'):
                login(request, user)
                return redirect('emp_dashboard')
            else:
                messages.error(request, "This account is not registered as an employer.")
                return redirect('employer_login')
        else:
            messages.error(request, "Invalid email/username or password.")
            return redirect('employer_login')

    return render(request, 'employer/login.html')

@login_required
def emp_logout(request):
    auth.logout(request)
    return redirect('employer_login')

def emp_dashboard(request):
    active_jobs_count = Job.objects.filter(status=True).count()
    total_applicants_count = Application.objects.values('job_seeker').distinct().count()
    new_applications_count = Application.objects.filter(status='Applied').count()
    recent_applications = Application.objects.select_related('job', 'seeker').order_by('-date')[:5]

    context = {
        'active_jobs_count': active_jobs_count,
        'total_applicants_count': total_applicants_count,
        'new_applications_count': new_applications_count,
        'recent_applications': recent_applications,
        'categories': Category.objects.filter(status=True)[:4],
        'featured_jobs': Job.objects.filter(status=True)[:4],
    }
    return render(request, 'employer/empindex.html', context)

def emp_reset_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        new_password = request.POST.get("new_password")
        confirm_password = request.POST.get("confirm_password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Email not found in our records.")
            return redirect("reset_password")

        if new_password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("reset_password")

        user.password = make_password(new_password)
        user.save()
        messages.success(request, "Password reset successful. You can now log in.")
        return redirect("login")

    return render(request, "employer/emp_reset_password.html")


@login_required
def employer_profile(request):
    try:
        employer = request.user.employer
    except Employer.DoesNotExist:
        messages.error(request, "Employer profile not found.")
        return redirect('emp_dashboard')

    posted_jobs = employer.job_set.all()
    if request.method == "POST":
        employer.full_name = request.POST.get('full_name', employer.full_name)
        employer.company_name = request.POST.get('company_name', employer.company_name)
        employer.company_location = request.POST.get('company_location', employer.company_location)
        employer.email = request.POST.get('email', employer.email)
        employer.phone = request.POST.get('phone', employer.phone)
        employer.company_website = request.POST.get('company_website', employer.company_website)
        employer.save()
        messages.success(request, "Profile updated successfully!")
        return redirect('employer_profile')

    return render(request, "employer/profile.html", {"employer": employer, "posted_jobs": posted_jobs})
