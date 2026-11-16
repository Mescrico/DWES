from wsgiref.simple_server import make_server


def aplicacion(environ, empezar_respuesta):
        
    ruta = environ["PATH_INFO"]

        
    if ruta == "/":
            
        estado = "200 OK"
                
        cuerpo = "Portada de la guia".encode("utf-8")
        
    elif ruta == "/hora":
            
        from datetime import datetime
            
        estado = "200 OK"
            
        cuerpo = f"Son las {datetime.now():%H:%M:%S}".encode("utf-8")
        
    else:
            
        estado = "404 Not Found"
            
        cuerpo = "Esa pagina no existe".encode("utf-8")

        
    empezar_respuesta(estado, [("Content-Type", "text/plain; charset=utf-8")])
        
    return [cuerpo]


servidor = make_server("127.0.0.1", 8000, aplicacion)
print("Atendiendo peticiones en http://127.0.0.1:8000")
servidor.serve_forever()