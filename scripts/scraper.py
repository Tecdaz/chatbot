import requests
import lxml.html as html
import csv

URL = "https://www.mercadolibre.com.ar/categorias#menu=categories"
XPATH_CONTENEDORES = './/div[@id="react-aria-1"]//div[@class="categories__container"]'

def generate_csv():
	with(open('../data/productos.csv', 'w', encoding='utf-8')) as f:
		columns = ['nombre', 'subcategoria', 'subcategoria link', 'categoria principal', 'categoria principal link',
				   'usado', 'economico', 'precio', 'tamaño', 'color', 'marca', 'edad']
		writer = csv.DictWriter(f, delimiter=',', fieldnames=columns)
		writer.writeheader()

def normalize_text(text):
	text = text.replace(',', '')
	return text.lower()


def parse_home(url):
	try:
		response = requests.get(url)
		if response.status_code == 200:
			home = response.content.decode('utf-8')
			parsed = html.fromstring(home)
			bloques = parsed.findall(XPATH_CONTENEDORES)
	except ValueError as ve:
		print(ve)

	f = open('../data/productos.csv', 'a', encoding='utf-8')
	columns = ['nombre', 'subcategoria', 'subcategoria link', 'categoria principal', 'categoria principal link']
	writer = csv.DictWriter(f, delimiter=',', fieldnames=columns)
	for bloque in bloques:
		producto = {}
		main_category_name = bloque.xpath('./h2/a/text()')[0]
		main_category_link = bloque.xpath('./h2/a/@href')[0]

		sub_categories = bloque.xpath('./ul//li/a/@href')

		for sub_category_link in sub_categories:
			response_sub_category = requests.get(sub_category_link)
			home = response_sub_category.content.decode('utf-8')
			parsed = html.fromstring(home)

			sub_category_name = parsed.xpath(
				'//h2[@class="ui-search-breadcrumb__title shops-custom-primary-font"]/text()')

			product_names = parsed.xpath(
				'//section[@class="ui-search-filter-groups shops__filter-groups"]/div[1]/h3[text()="Categorías" or text()="Categorias"]/../ul//li/a/span[@class="ui-search-filter-name shops-custom-secondary-font"]/text()')

#Agrega un producto por cada subcategoria
			if len(sub_category_name) > 0:
				producto['nombre']= normalize_text(sub_category_name[0])
				producto['subcategoria'] = normalize_text(sub_category_name[0])
			else:
				producto['nombre'] = ''
				producto['subcategoria'] = ''
			producto['subcategoria link'] = sub_category_link
			producto['categoria principal'] = normalize_text(main_category_name)
			producto['categoria principal link'] = main_category_link
			writer.writerow(producto)

#Agrega cada producto de la subcategoria
			for product_name in product_names:
				nombre = normalize_text(product_name)
				nombres = nombre.split(' y ')
				for nombre_lista in nombres:
					producto['nombre'] = nombre_lista
					lista_subcategoria = [normalize_text(name) for name in sub_category_name]
					if len(lista_subcategoria) > 0:
						producto['subcategoria'] = lista_subcategoria[0]
					else:
						producto['subcategoria'] = ''
					producto['subcategoria link'] = sub_category_link
					producto['categoria principal'] = normalize_text(main_category_name)
					producto['categoria principal link'] = main_category_link
					writer.writerow(producto)
					print(producto)
	f.close()

def run():
	generate_csv()
	parse_home(URL)


if __name__ == '__main__':
	run()
