from django.urls import path
from showcase import views

urlpatterns = [
    path("", views.home, name="home"),
    path("work/<slug:slug>/", views.project, name="project"),
    path("resume/", views.resume, name="resume"),
    path("assets/<path:filename>", views.asset, name="asset"),
    path("favicon.ico", views.favicon, name="favicon"),
]
handler404 = "showcase.views.not_found"

