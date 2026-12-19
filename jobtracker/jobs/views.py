from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JobForm
from .models import Job


def signup(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("job_list")
    return render(request, "registration/signup.html", {"form": form})


@login_required
def job_list(request):
    jobs = Job.objects.filter(user=request.user)
    counts = dict(jobs.order_by().values_list("status").annotate(Count("id")))
    summary = [(label, counts.get(key, 0)) for key, label in Job.STATUS_CHOICES]

    search = request.GET.get("q", "")
    status = request.GET.get("status", "")
    if search:
        jobs = jobs.filter(company__icontains=search)
    if status:
        jobs = jobs.filter(status=status)

    context = {
        "jobs": jobs,
        "summary": summary,
        "choices": Job.STATUS_CHOICES,
        "q": search,
        "status": status,
    }
    return render(request, "jobs/job_list.html", context)


@login_required
def job_create(request):
    form = JobForm(request.POST or None)
    if form.is_valid():
        job = form.save(commit=False)
        job.user = request.user
        job.save()
        return redirect("job_list")
    return render(request, "jobs/job_form.html", {"form": form, "title": "Add job"})


@login_required
def job_update(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)
    form = JobForm(request.POST or None, instance=job)
    if form.is_valid():
        form.save()
        return redirect("job_list")
    return render(request, "jobs/job_form.html", {"form": form, "title": "Edit job"})


@login_required
def job_delete(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)
    if request.method == "POST":
        job.delete()
        return redirect("job_list")
    return render(request, "jobs/job_confirm_delete.html", {"job": job})
