from django.shortcuts import render, get_object_or_404
from .models import Articolo, Giornalista


#  Create your views here.
def home(request):
    """
    a = ""
    g = ""
    for art in Articolo.objects.all():
        a += (art.titolo + "<br>")

    for gio in Giornalista.objects.all():
        g += (gio.nome + "<br>")
    response = "Articoli:<br>" + a + "<br>Giornalista:<br>" + g

    return HttpResponse("<h1>" + response + "</h1>")
    """
    """
    a = []
    g = []
    for art in Articolo.objects.all():
        a.append(art.titolo)
    
    for gio in Giornalista.objects.all():
        g.append(gio.nome)

    response = str(a) + "<br>" + str(g)
    print(response)
    
    return HttpResponse("<h1>" + response + "</h1>")
    """
    articoli = Articolo.objects.all()
    giornalisti = Giornalista.objects.all()
    context = {"articoli": articoli, "giornalisti": giornalisti}
    print(context)
    return render(request, "homepage.html", context)

def articoloDetailView(request, pk):
    articolo = get_object_or_404(Articolo, pk=pk)
    context = {"articolo": articolo}
    return render(request, "articolo_detail.html", context)

def listaArticoli(request, pk=None):
    if pk:
        articoli = Articolo.objects.filter(giornalista_id=pk)
    else:
       articoli = Articolo.objects.all() 
    context = {
        'articoli': articoli,
        'pk':pk
    }
    return render(request, 'lista_articoli.html', context)

def queryBase(request):

    articoli_cognome = Articolo.objects.filter(giornalista__cognome='Rossi')
    
    numero_totale_articoli = Articolo.objects.count()
    
    giornalista_3 = Giornalista.objects.get(id=3)
    numero_articoli_giornalista_3 = Articolo.objects.filter(giornalista = giornalista_3).count()

    articoli_ordinati = Articolo.objects.order_by('-visualizzazioni')

    articoli_senza_visualizzazioni = Articolo.objects.filter(visualizzazioni=0)
    context = {
            'articoli_cognome': articoli_cognome,
            'numero_totale_articoli':numero_totale_articoli,
            'numero_articoli_giornalista_3':numero_articoli_giornalista_3,
            'articoli_ordinati':articoli_ordinati,
            'articoli_senza_visualizzazioni':articoli_senza_visualizzazioni,
        }
    return render(request, 'query.html', context)