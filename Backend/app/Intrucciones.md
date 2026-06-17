Iniciar codigo 

```code 
uvicorn app.main:app --reload
```
esto abrira un local donde usando swagger podemos ingresar el token de github para revisar el response que se nos otorga, este deberia ser los respositorios que cumplen con las acciones necesarias para generar el readme similar al generado en MARKDOWN.md 

desde una GUI podemos modificarlo de forma dinamica para poder mejorar el resultado final de nuestro readme 

ingresando a swagger veremos la informacion de la API

```code
http://127.0.0.1:8000/docs#/
```
