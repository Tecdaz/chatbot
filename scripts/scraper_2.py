import requests
from bs4 import BeautifulSoup
import sys
from lxml import etree



def obtener_links() -> list:
    url_mercado_libre = 'https://www.mercadolibre.com.ar/'
    response = requests.get(url_mercado_libre)
    soup = BeautifulSoup(response.content, 'html.parser')
    links_categorias = soup.find_all('a', class_='category')
    links = [link.get('href') for link in links_categorias]
    return links



def obtener_productos():
    links_categorias = obtener_links()
    for link in links_categorias:
        response = requests.get(link)
        soup = BeautifulSoup(response.content, 'html.parser')
        nombre_categoria = soup.find('h2',class_="category-list__title").text
        dom = etree.HTML(str(soup))
        links_productos = dom.xpath('//div[@class="andes-card andes-card--flat andes-card--padding-16 andes-card--animated"]//a[@class="splinter-link"]/@href')
        for link_producto in links_productos:
            response = requests.get(link_producto)
            soup = BeautifulSoup(response.content, 'html.parser')
            nombre_producto = soup.find('h1')
            if nombre_producto:
                nombre_producto = nombre_producto.text
                precio_producto = soup.find('span',class_="andes-money-amount__fraction").text
                caracteristicas_tabla = soup.find('tbody', class_="andes-table__body")
                if caracteristicas_tabla:
                    nombres = caracteristicas_tabla.find_all('div')
                    nombres = [valor.text for valor in nombres]
                    valores = caracteristicas_tabla.find_all('span')
                    valores = [valor.text for valor in valores]
                    caracteristicas = dict(zip(nombres, valores))
                    print(f'Categoria: {nombre_categoria} - Producto: {nombre_producto} - Precio: {precio_producto} - Caracteristicas: {caracteristicas}')

if __name__ == "__main__":
    obtener_productos()