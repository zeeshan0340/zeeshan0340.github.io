from pathlib import Path

from django.conf import settings
from django.http import FileResponse, Http404
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .content import FILTERS, JOBS, PERSON, PROJECTS, SKILLS

PUBLIC = settings.BASE_DIR / "assets"
TYPES = {".svg":"image/svg+xml", ".css":"text/css", ".js":"text/javascript",
         ".png":"image/png", ".woff2":"font/woff2"}
FILES = {f.relative_to(PUBLIC).as_posix(): f for f in PUBLIC.rglob("*")
         if f.is_file() and f.suffix in TYPES and not f.is_symlink()}


def identity(request):
    return {"person": PERSON}


@require_safe
def home(request):
    area = request.GET.get("area", "all")
    if area not in dict(FILTERS):
        area = "all"
    return render(request, "home.html", {
        "projects": PROJECTS, "skills": SKILLS, "jobs": JOBS, "filters": FILTERS,
        "area": area, "visible_count": sum(area == "all" or area in p["category"] for p in PROJECTS),
    })


@require_safe
def project(request, slug):
    selected = next((p for p in PROJECTS if p["slug"] == slug), None)
    if not selected:
        raise Http404
    return render(request, "project.html", {"p": selected, "others": [p for p in PROJECTS if p != selected]})


@require_safe
def asset(request, filename):
    file = FILES.get(filename)
    if file is None:
        raise Http404
    response = FileResponse(file.open("rb"), content_type=TYPES[file.suffix])
    response["Cache-Control"] = "no-cache, must-revalidate"
    return response


def favicon(request):
    return asset(request, "logo.svg")


@require_safe
def resume(request):
    document = PUBLIC / "documents" / "Zeeshan_Hassan_Resume.pdf"
    return FileResponse(document.open("rb"), as_attachment=True, filename=document.name, content_type="application/pdf")


def not_found(request, exception):
    return render(request, "404.html", status=404)

