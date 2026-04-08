from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("register/", views.register_view, name="register"),
    path("profil/", views.profil, name="profil"),
    path("register/conf/", views.register_conf, name="register_conf"),
    path("team/", views.team, name="team"),
    path("temoignage/add/", views.add_temoignage, name="add_temoignage"),
    path("resultats/", views.filtres_resultats, name="resultats"),
    path("resultats/service/<str:service_key>/", views.resultats_service, name="resultats_service"),
    path("confirmation/", views.confirmation_modification, name="confirmation_modification"),
    path("decouverte/", views.decouverte_view, name="decouverte"),
    path("services/", views.services, name="services"),
    path("confidentialite/", views.confidentialite, name="confidentialite"),
    path("charte/", views.charte, name="charte"),
    path("faq/", views.faq, name="faq"),
    path("rdv/<int:user_id>/", views.rdv_view, name="rdv"),
    path("about/", views.about, name="about"),
]
