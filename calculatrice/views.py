from django.shortcuts import render

def index(request):
    resultat = None
    if request.method == "POST":
        try:
            nombre1 = float(request.POST.get("nombre1"))
            nombre2 = float(request.POST.get("nombre2"))
            operation = request.POST.get("operation")

            if operation == "addition":
                resultat = nombre1 + nombre2
            elif operation == "soustraction":
                resultat = nombre1 - nombre2
            elif operation == "multiplication":
                resultat = nombre1 * nombre2
            elif operation == "division":
                resultat = nombre1 / nombre2
        except Exception as e:
            resultat = f"Erreur : {e}"

    return render(request, "calculatrice/index.html", {"resultat": resultat})