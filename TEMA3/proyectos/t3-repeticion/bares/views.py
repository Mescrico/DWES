from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound
from django.utils.html import escape

# Create your views here.
def portada(request):
    return HttpResponse(
        "<h1>Bares</h1>"
        "<p>What sup my fellow costumers</p>"
    )

def listado(request):
    contexto = {"bares": BARES}
    return render(request, "bares/listado.html", contexto)

def inspector(request):
    return HttpResponse(       
        f"method: {request.method}\n"   
        f"path:   {request.path}\n"    
        f"GET:    {dict(request.GET)}\n"
        f"REMOTE_ADDR:  {request.META["REMOTE_ADDR"]}\n"
        f"HOST:    {request.headers.get('Host','')}\n", 
        content_type="text/plain; charset=utf-8",
        # Aparece mi IP porque he entrado con mi IP
    )

def buscar(request):
    valores = request.GET.getlist("q")
    termino = valores[0].casefold() if valores else ""
    if termino == "":
        return HttpResponse(
            "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
        )
    aviso = ""
    if len(valores) > 1:
        aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
    return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>")

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña", "plato": "Guiso de papas"},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo", "plato": "Paella"},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La <b>Viña</b>", "plato": "Guindillas a la escocesa"},
]

def detalle(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return render(request, "bares/detalle.html", {"bar": bar})
    return HttpResponseNotFound("No hay ningun bar con ese identificador")

def plato(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return HttpResponse(f"<h1>{bar['nombre']}</h1><p>Plato: {bar['plato']}</p>")
    return HttpResponseNotFound("No hay ningun bar con ese identificador")