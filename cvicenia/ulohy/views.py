from django.shortcuts import render, HttpResponse

def ahoj(request):
    return HttpResponse("Ahoj svet!")

def o_mne(request):
    kontext = {
        "meno": "Anastasiia",
        "vek": 18,
        "zaluby": ["fitko", "auta", "hudba"],
    }
    return render(request, "ulohy/o_mne.html", kontext)

def rozvrh(request):
    hodiny = [
        {"cislo": 1, "predmet": "Programovenie"},
        {"cislo": 2, "predmet": "Programovenie"},
        {"cislo": 3, "predmet": "Programovenie"},
        {"cislo": 4, "predmet": "Anglicky jazyk"},
        {"cislo": 5, "predmet": "IOT"},
        {"cislo": 6, "predmet": "IOT"}
    ]
    return render(request, "ulohy/rozvrh.html", {"den": "Piatok", "hodiny": hodiny})

def pozdrav(request):
    meno = request.GET.get("meno", "") # .get najde a vrati hodnotu prvku s indexom(klucom) meno, ak ho nenajde vlozi prazdny string
    return render(request, "ulohy/pozdrav.html", {"meno": meno})

def sucet(request):
    ans = None
    if request.method == "POST":
        num1 = request.POST["num1"]
        num2 = request.POST["num2"]
        ans = int(num1) + int(num2)
    return render(request, "ulohy/sucet.html", {"ans": ans})

def kalkulacka(request):
    ans = None
    if request.method == "POST":
        num1 = request.POST["num1"]
        num2 = request.POST["num2"]
        znak = request.POST["znak"]
        if znak == "+":
            ans = int(num1) + int(num2)
        elif znak == "-":
            ans = int(num1) - int(num2)
        elif znak == "*":
            ans = int(num1) * int(num2)
        
    return render(request, "ulohy/kalkulacka.html", {"ans": ans})

def obdlznik(request): 
    obsah = None 
    obvod = None
    if request.method == "POST":
        num1 = float(request.POST["num1"])
        num2 = float(request.POST["num2"])

        obsah = round(num1 * num2, 2)
        obvod = round(2*(num1 + num2), 2)

    return render(request, "ulohy/obdlznik.html", {"obsah": obsah, "obvod": obvod})

def index(request):
    return render(request, "ulohy/index.html")