from django.shortcuts import render, HttpResponse

def domace(request):
    kontext = {
        "meno": "Anastasiia",
    }
    return render(request, "domace/o_mne.html", kontext)
def du_index(request):
    return render(request, "domace/du_index.html")
def du2_(request):
    kontext = {
        "meno": "Anastasiia",
        "trieda": "3.at",
        "vek": 18,
        "predmety": ["programovanie", "matematika", "3D technologie"],
    }
    return render(request, "domace/du2_.html", kontext)
def du3_teplota(request):
    vysledok = ""

    if request.method == "POST":
        hodnota = float(request.POST.get("tep"))
        konverzia = request.POST.get("smer")

        if konverzia == "c>f":
            prevedena_teplota = (hodnota * 1.8) + 32
            vysledok = f"{round(prevedena_teplota, 1)} °F"

        else:
            prevedena_teplota = (hodnota - 32) / 1.8
            vysledok = f"{round(prevedena_teplota, 1)} °C"

    return render(request, "domace/du3_teplota.html", {"ans": vysledok})

def du_index(request):
    return render(request, "domace/du_index.html")