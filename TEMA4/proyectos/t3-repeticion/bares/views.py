from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseNotFound, Http404, HttpResponseNotAllowed
from django.utils.html import escape
from bares import datos
# Create your views here.
def portada(request):
    barrio = request.COOKIES.get("barrio", "")
    visitas = leer_visita(request)
    if barrio not in BARRIOS:
        # La cookie viene del cliente: puede faltar o traer cualquier cosa.   
        barrio = ""
    visitas += 1
    
    contexto = { 
        "bares": datos.listar_bares(),
        "barrios": BARRIOS,
        "barrio": barrio,
        "bares_barrio": datos.bares_por_barrio(barrio),
        "visitas": visitas
    }
    response = render(request, "bares/portada.html", contexto)
    response.set_cookie("visitas", str(visitas), max_age=UN_MES, httponly=True, samesite="Lax")
    return response

def leer_visita(request):
    visitas = request.COOKIES.get("visitas", "0")
    try:
        visitas = int(visitas)
    except ValueError:
        visitas = 0
    if visitas < 0:
        visitas = 0
    return visitas

def listado(request):
    contexto = {"bares": datos.listar_bares()}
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

# def buscar(request):
#     valores = request.GET.getlist("q")
#     termino = valores[0].casefold() if valores else ""
#     if termino == "":
#         return HttpResponse(
#             "Escribe un término de búsqueda: /bares/buscar/?q=camarones"
#         )
#     aviso = ""
#     if len(valores) > 1:
#         aviso = "<p>El parámetro q llegó repetido; solo se atiende al primero.</p>"
#     return HttpResponse(f"{aviso}<p>Buscando «{escape(termino)}»...</p>")

BARES = [
    {"id": 1, "nombre": "Casa Felipe", "barrio": "La Viña", "plato": "Guiso de papas"},
    {"id": 2, "nombre": "El Faro", "barrio": "El Pópulo", "plato": "Paella"},
    {"id": 3, "nombre": "Bar Cañailla", "barrio": "La <b>Viña</b>", "plato": "Guindillas a la escocesa"},
]

def detalle(request, pk):
    bar = datos.obtener_bar(pk)
    if bar is None:
        raise Http404("No hay ningun bar con ese identificador")
    if bar["id"] == pk:
        return render(request, "bares/detalle.html", {"bar": bar, "otrosBares": datos.bares_por_barrio(bar["barrio"])})

def plato(request, pk):
    for bar in BARES:
        if bar["id"] == pk:
            return HttpResponse(f"<h1>{bar['nombre']}</h1><p>Plato: {bar['plato']}</p>")
    return HttpResponseNotFound("No hay ningun bar con ese identificador")

def buscar(request):
    termino = request.GET.get("q", "").strip()

    if termino:
        resultados = datos.buscar_bares(termino)
    else:
        resultados = datos.listar_bares()

    contexto = {"resultados": resultados, "q": termino}
    return render(request, "bares/buscar.html", contexto)

BARRIOS = ["La Viña", "El Pópulo", "Santa María"]
def validar_sugerencia(valores):
    """Devuelve la lista de errores de una sugerencia; vacía si es válida."""
    errores = []
    if valores["nombre"] == "":
        errores.append("Escribe el nombre del bar.")
    if valores["barrio"] not in BARRIOS:
        errores.append("Elige un barrio de la lista.")
    try:
        precio = float(valores["precio"].replace(",", "."))
    except ValueError:
        precio = None
    if precio is None or not 1 <= precio <= 100:
        errores.append("El precio medio debe ser un número entre 1 y 100.")
    return errores

def sugerir(request):
    valores = {"nombre": "", "barrio": "", "precio": "", "comentario": ""}
    errores = []
    resumen = None
    if request.method == "POST":
        #El cliente ha enviado el formulario vamos a procesar
        valores["nombre"] = request.POST.get("nombre", "").strip()
        valores["barrio"] = request.POST.get("barrio", "").strip()
        valores["precio"] = request.POST.get("precio", "").strip()
        valores["comentario"] = request.POST.get("comentario", "").strip()
        errores = validar_sugerencia(valores)
        if not errores:
            request.session["ultima_sugerencia"] = valores["nombre"]
            return redirect(sugerencia_enviada)
        
    else:
        #Es la primera peticion a la url de sugerir (GET)
        pass
    contexto = {
        "valores": valores,
        "errores": errores,
        "resumen": resumen,
        "barrios": BARRIOS,
    }
    return render(request, "bares/sugerir.html", contexto)

def sugerencia_enviada(request):
    contexto = {"nombre": request.session.get("ultima_sugerencia", "")}
    return render(request, "bares/sugerencia_enviada.html", contexto)

UN_MES = 60*60*24*30 #segundos

def elegir_barrio(request):
    if request.method != "POST":
        return HttpResponseNotAllowed(["POST"])
    barrio = request.POST.get("barrio","")
    respuesta = redirect("portada")
    visitas = request.COOKIES.get("visitas", "0")
    
    respuesta.set_cookie("visitas", visitas, max_age=UN_MES, httponly=True, samesite="Lax")
    if barrio in BARRIOS:
        respuesta.set_cookie("barrio", barrio, max_age=UN_MES, httponly=True, samesite="Lax")
    else:
        respuesta.delete_cookie("barrio")
    return respuesta
