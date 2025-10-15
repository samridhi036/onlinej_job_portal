from .models import Job, Application
from django.db.models import Q

def recommend_jobs(job_seeker, top_n=20):

    seeker_skills = set(job_seeker.skills.values_list("name", flat=True))
    seeker_location = job_seeker.location
    seeker_experience = job_seeker.experience

    scored_jobs = []

    for job in Job.objects.all():
        score = 0

        # Skills
        job_skills = set(job.required_skills.values_list("name", flat=True))
        overlap = seeker_skills.intersection(job_skills)
        if job_skills:
            score += len(overlap) / len(job_skills)

        # Location
        if seeker_location and seeker_location.lower() in job.location.lower():
            score += 0.3

        # Experience
        if seeker_experience and job.min_experience is not None:
            if seeker_experience >= job.min_experience:
                score += 0.2

        # previous applications
        applied_job_ids = Application.objects.filter(
            job_seeker=job_seeker
        ).values_list("job_id", flat=True)
        if job.id in applied_job_ids:
            score += 0.1

        if score > 0:
            scored_jobs.append({"job": job, "score": score})

    # Sort by score (high to low)
    scored_jobs = sorted(scored_jobs, key=lambda x: x["score"], reverse=True)

    return scored_jobs[:top_n]
