from datetime import date, timedelta

from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .form import UserForm
from .models import CentreInteret, SituationMatrimoniale, Temoignage, User


SERVICE_AGE_RANGES = {
    User.SERVICE_JEUNE: {
        "label": "Rencontre Jeune (17-23)",
        "min_age": 17,
        "max_age": 23,
    },
    User.SERVICE_ADULTE: {
        "label": "Rencontre Adulte (23-50)",
        "min_age": 23,
        "max_age": 50,
    },
    User.SERVICE_SENIOR: {
        "label": "Rencontre Senior (50 et +)",
        "min_age": 50,
        "max_age": None,
    },
}


def filter_users_by_age_range(users, min_age=None, max_age=None):
    if min_age is not None:
        latest_birthdate = date.today() - timedelta(days=min_age * 365.25)
        users = users.filter(birthday__lte=latest_birthdate)
    if max_age is not None:
        earliest_birthdate = date.today() - timedelta(days=(max_age + 1) * 365.25)
        users = users.filter(birthday__gte=earliest_birthdate)
    return users


def get_discovery_context(users, **filters):
    return {
        "users": users.distinct(),
        "selected_service": filters.get("selected_service", ""),
        "selected_sexe": filters.get("selected_sexe", ""),
        "selected_age_min": filters.get("selected_age_min", ""),
        "selected_age_max": filters.get("selected_age_max", ""),
        "selected_location": filters.get("selected_location", "Toutes les villes"),
        "selected_interest": filters.get("selected_interest", ""),
        "services_age": SERVICE_AGE_RANGES,
    }


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email, password=password)
            request.session["user_id"] = user.id
            return redirect("decouverte")
        except User.DoesNotExist:
            messages.error(request, "Identifiants invalides")

    return render(request, "login.html")


def register_view(request):
    if request.method == "POST":
        nom = request.POST.get("nom")
        prenom = request.POST.get("prenom")
        surnom = request.POST.get("surnom")
        birthday = request.POST.get("birthday")
        email = request.POST.get("email")
        password = request.POST.get("password")
        profession = request.POST.get("profession")
        situation_id = request.POST.get("situation_matrimoniale")

        situation = SituationMatrimoniale.objects.get(id=situation_id) if situation_id else None

        User.objects.create(
            nom=nom,
            prenom=prenom,
            surnom=surnom,
            birthday=birthday,
            email=email,
            password=password,
            profession=profession,
            situation_matrimoniale=situation,
        )
        messages.success(request, "Inscription réussie, veuillez vous connecter.")
        return redirect("register_conf")

    situations = SituationMatrimoniale.objects.all()
    return render(request, "register.html", {"situations": situations})


def home(request):
    return render(request, "home.html")


def confidentialite(request):
    return render(request, "confidentialite.html")


def faq(request):
    return render(request, "faq.html")


def about(request):
    return render(request, "about.html")


def charte(request):
    return render(request, "charte.html")


def register_conf(request):
    return render(request, "register_conf.html")


def prof_decouverte(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    users = User.objects.exclude(id=user_id)
    return render(request, "decouverte.html", get_discovery_context(users))


def decouverte(request):
    if "user_id" not in request.session:
        return redirect("login")

    users = User.objects.exclude(id=request.session["user_id"])
    return render(request, "decouverte.html", get_discovery_context(users))


def decouverte_view(request):
    user_id = request.session.get("user_id")
    if not user_id:
        return redirect("login")

    users = User.objects.exclude(id=user_id)
    sexe = request.GET.get("sexe")
    service_key = request.GET.get("service")
    age_min = request.GET.get("age_min")
    age_max = request.GET.get("age_max")
    localisation = request.GET.get("location")
    interest = request.GET.get("interest")

    if sexe:
        users = users.filter(sexe=sexe)

    if service_key in SERVICE_AGE_RANGES:
        service = SERVICE_AGE_RANGES[service_key]
        users = filter_users_by_age_range(users, service["min_age"], service["max_age"])

    users = filter_users_by_age_range(
        users,
        int(age_min) if age_min else None,
        int(age_max) if age_max else None,
    )

    if localisation and localisation != "Toutes les villes":
        users = users.filter(localisation=localisation)

    if interest:
        users = users.filter(centres_interet__nom__icontains=interest)

    return render(
        request,
        "decouverte.html",
        get_discovery_context(
            users,
            selected_service=service_key or "",
            selected_sexe=sexe or "",
            selected_age_min=age_min or "",
            selected_age_max=age_max or "",
            selected_location=localisation or "Toutes les villes",
            selected_interest=interest or "",
        ),
    )


def profil(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = get_object_or_404(User, id=request.session["user_id"])

    if request.method == "POST":
        user.nom = request.POST.get("nom", user.nom)
        user.prenom = request.POST.get("prenom", user.prenom)
        user.profession = request.POST.get("profession", user.profession)
        user.biographie = request.POST.get("biographie", user.biographie)
        user.localisation = request.POST.get("localisation", user.localisation)

        birthday = request.POST.get("birthday")
        if birthday:
            user.birthday = birthday

        situation_id = request.POST.get("situation_matrimoniale")
        if situation_id:
            user.situation_matrimoniale_id = situation_id

        interets_ids = request.POST.getlist("centres_interet")
        user.centres_interet.set(interets_ids)

        if "photo" in request.FILES:
            user.photo = request.FILES["photo"]

        user.save()
        return redirect("confirmation_modification")

    situations = SituationMatrimoniale.objects.all()
    interets = CentreInteret.objects.all()

    return render(
        request,
        "profil.html",
        {
            "user": user,
            "form": UserForm(instance=user),
            "situations": situations,
            "interets": interets,
        },
    )


def confirmation_modification(request):
    return render(request, "confirmation.html")


def rdv_view(request, user_id):
    if "user_id" not in request.session:
        return redirect("login")

    cible = User.objects.get(id=user_id)
    return render(request, "rdv.html", {"cible": cible})


def team(request):
    if "user_id" not in request.session:
        return redirect("login")

    temoignages = Temoignage.objects.all().order_by("date_publication")
    for temoignage in temoignages:
        temoignage.range_rating = range(temoignage.rating)

    return render(request, "team.html", {"temoignages": temoignages})


def logout_view(request):
    request.session.flush()
    return redirect("home")


def add_temoignage(request):
    if "user_id" not in request.session:
        return redirect("login")

    user = User.objects.get(id=request.session["user_id"])

    if request.method == "POST":
        Temoignage.objects.create(
            nom_user=user,
            message=request.POST.get("message"),
            rating=request.POST.get("rating"),
        )
    return redirect("team")


def filtres_resultats(request):
    users = User.objects.all()
    sexe = request.GET.get("sexe")
    service_key = request.GET.get("service")
    age_min = request.GET.get("age_min")
    age_max = request.GET.get("age_max")
    location = request.GET.get("location")
    interest = request.GET.get("interest")

    if sexe:
        users = users.filter(sexe=sexe)

    if service_key in SERVICE_AGE_RANGES:
        service = SERVICE_AGE_RANGES[service_key]
        users = filter_users_by_age_range(users, service["min_age"], service["max_age"])

    users = filter_users_by_age_range(
        users,
        int(age_min) if age_min else None,
        int(age_max) if age_max else None,
    )

    if location and location != "Toutes les villes":
        users = users.filter(localisation=location)

    if interest:
        users = users.filter(centres_interet__nom__icontains=interest)

    return render(request, "resultats.html", {"users": users.distinct()})


def resultats_service(request, service_key):
    service = SERVICE_AGE_RANGES.get(service_key)
    if not service:
        return redirect("team")

    users = filter_users_by_age_range(
        User.objects.all(),
        service["min_age"],
        service["max_age"],
    )

    return render(
        request,
        "resultats_service.html",
        {
            "users": users.distinct(),
            "service": service["label"],
            "service_key": service_key,
        },
    )


def services(request):
    return render(request, "services.html", {"sexe": getattr(request.user, "sexe", None)})
