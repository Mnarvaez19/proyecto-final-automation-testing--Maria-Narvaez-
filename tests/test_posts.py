from pages.posts_api_page import PostsApi
from utils.logger import logger
import pytest_check as check

api = PostsApi()

def test_get_one_posts():
    logger.info("Obteniendo un post")
    response = api.get_one_post(1)

    check.equal(response.status_code, 200, "STATUS INCORRECTO")

    body = response.json()
    
    check.equal(body["id"], 1, "EL ID NO COINCIDE")

def test_post():
    logger.info("Obteniendo todos los post")
    response = api.get_post() 

    check.equal(response.status_code, 200, "STATUS INCORRECTO")

    posts = response.json()

    check.is_true(len(posts) > 0, "No se obtuvieron posts")
    check.is_true(isinstance(posts, list), "LA RESPUESTA NO ES UNA LISTA")


def test_create_post(posts_data):
    logger.info("Creando un Posts")

    response = api.create_posts(
        posts_data["title"],
        posts_data["body"],
        posts_data["userId"]
    )

    check.equal(response.status_code, 201, "NO SE CREO EL POST")

def test_delete_post():
    logger.info("Borrando un post")
    
    response = api.delete_post(1)

    check.equal(
        response.status_code, 
        200, 
        "NO SE PUDO BORRAR EL POST"
    )

def test_get_one_post_not_found():
    logger.info("Intentando obtener un post que no existe")
    
    response = api.get_one_post(9999)

    check.equal(
        response.status_code,
        404,
        "SE ESPERABA UN CODIGO 404 PERO SE RECIBIO OTRO"
    )

def test_create_post_invalid_data():
    logger.info("Intentando crear un post con datos inválidos")

    response = api.create_posts(
        title=12345,
        body=None,    
        user_id="usuario_invalido" 
    )

    check.equal(
        response.status_code,
        400,
        "SE ESPERABA UN CODIGO 400 (BAD REQUEST) POR DATOS INVALIDOS"
    )

def test_delete_post_not_found():
    logger.info("Intentando borrar un post que no existe")
    
    response = api.delete_post(9999)

    check.equal(
        response.status_code,
        404,
        "SE ESPERABA ERROR 404 AL INTENTAR BORRAR UN RECURSO INEXISTENTE"
    )

