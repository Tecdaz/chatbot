import requests
from bs4 import BeautifulSoup
from lxml import etree
import csv


def obtener_links() -> list:
    url_mercado_libre = 'https://www.mercadolibre.com.ar/'
    response = requests.get(url_mercado_libre)
    soup = BeautifulSoup(response.content, 'html.parser')
    links_categorias = soup.find_all('a', class_='category')
    links = [link.get('href') for link in links_categorias]
    return links


def obtener_productos():
    links_categorias = obtener_links()
    db = open('info.csv', 'a', encoding='utf-8')
    columns = ['nombre', 'link', 'categoria',
               'link_categoria', 'precio', 'caracteristicas']

    exitos = 0

    writer = csv.DictWriter(db, delimiter='|', fieldnames=columns)
    for link in links_categorias:
        response = requests.get(link)
        while response.status_code != 200:
            response = requests.get(link)
        soup = BeautifulSoup(response.content, 'html.parser')
        nombre_categoria = soup.find('h2', class_="category-list__title")
        contador = 0
        while nombre_categoria is None:
            response = requests.get(link)
            soup = BeautifulSoup(response.content, 'html.parser')
            nombre_categoria = soup.find('h2', class_="category-list__title")
            contador += 1
            print('retry: nombre_categoria ', contador, ' Exitos: ', exitos)

        nombre_categoria = nombre_categoria.text
        dom = etree.HTML(str(soup))
        links_productos = dom.xpath(
            '//div[@class="andes-card andes-card--flat andes-card--padding-16 andes-card--animated"]//a[@class="splinter-link"]/@href')
        for link_producto in links_productos:
            producto_completo = {}
            response = requests.get(link_producto)
            soup = BeautifulSoup(response.content, 'html.parser')
            nombre_producto = soup.find('h1', class_="ui-pdp-title")
            contador = 0
            while nombre_producto is None:
                response = requests.get(link_producto)
                soup = BeautifulSoup(response.content, 'html.parser')
                nombre_producto = soup.find('h1', class_="ui-pdp-title")
                contador += 1
                print('retry: nombre_producto ', contador, ' Exitos: ', exitos)

            nombre_producto = nombre_producto.text
            precio_producto = soup.find(
                'span', class_="andes-money-amount__fraction")
            contador = 0
            while precio_producto is None:
                response = requests.get(link_producto)
                soup = BeautifulSoup(response.content, 'html.parser')
                precio_producto = soup.find(
                    'span', class_="andes-money-amount__fraction")
                contador += 1
                print('retry: precio_producto ', contador, ' Exitos: ', exitos)

            precio_producto = precio_producto.text
            caracteristicas_tabla = soup.find(
                'tbody', class_="andes-table__body")

            contador = 0
            while (caracteristicas_tabla is None) and (contador < 100):
                response = requests.get(link_producto)
                soup = BeautifulSoup(response.content, 'html.parser')
                caracteristicas_tabla = soup.find(
                    'tbody', class_="andes-table__body")
                contador += 1
                print('retry: caracteristicas_tabla , nombre: ',
                      nombre_producto, " ", contador, ' Exitos: ', exitos)
            if contador == 100:
                continue
            nombres = caracteristicas_tabla.find_all('div')
            nombres = [valor.text for valor in nombres]
            valores = caracteristicas_tabla.find_all('span')
            valores = [valor.text for valor in valores]
            caracteristicas = dict(zip(nombres, valores))

            precio_producto = precio_producto.replace('.', '')
            precio_producto = int(precio_producto)

            producto_completo['nombre'] = nombre_producto
            producto_completo['link'] = link_producto
            producto_completo['categoria'] = nombre_categoria
            producto_completo['link_categoria'] = link
            producto_completo['precio'] = precio_producto
            producto_completo['caracteristicas'] = caracteristicas
            writer.writerow(producto_completo)
            exitos += 1
    db.close()


if __name__ == "__main__":
    obtener_productos()
