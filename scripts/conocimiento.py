import csv
from scraper import normalize_text, MARCAS, COLORES, TAMANIOS, EDADES


def productos():
	f = open('../data/lookups/productos.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: producto\n')
	f.write('  examples: |\n')

	with(open('../data/productos.csv', 'r')) as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if not ((row['nombre'] == '') or ('otros' in row['nombre'])):
				f.write(f'    - {row["nombre"]}\n')

	f.close()


def categorias():
	f = open('../data/lookups/categorias.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: categoria\n')
	f.write('  examples: |\n')

	categorias = set()
	with(open('../data/productos.csv', 'r')) as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if not ((row['subcategoria'] == '') or ('otros' in row['subcategoria'])):
				categorias.add(row['subcategoria'])
			categorias.add(row['categoria principal'])

	for categoria in categorias:
		f.write(f'    - {categoria}\n')

	f.close()


def marcas():
	f = open('../data/lookups/marcas.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: marca\n')
	f.write('  examples: |\n')

	for marca in MARCAS:
		f.write(f'    - {normalize_text(marca)}\n')

	f.close()


def colores():
	f = open('../data/lookups/colores.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: color\n')
	f.write('  examples: |\n')

	for color in COLORES:
		f.write(f'    - {normalize_text(color)}\n')

	f.close()




def precio():
	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Precios\n')

	with open('../data/productos.csv', 'r', encoding='utf-8') as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			prolog.write(f'precio("{row["nombre"]}", {row["precio"]}).\n')

	prolog.close()


def usado():
	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Usados\n')

	with open('../data/productos.csv', 'r', encoding='utf-8') as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if row['usado'] == 'true':
				prolog.write(f'usado("{row["nombre"]}").\n')

	prolog.close()


def producto_completo():
	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Productos completos\n')

	with open('../data/productos.csv', 'r', encoding='utf-8') as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if not ((row['nombre'] == '') or ('otros' in row['nombre'])):
				categoria = row['subcategoria']
				categoria2 = row['categoria principal']
				if row['usado'] == 'true':
					usado = 'usado'
				else:
					usado = 'nuevo'
				precio = row['precio']
				tamanio = row['tamaño']
				color = row['color']
				marca = row['marca']
				edad = row['edad']

				prolog.write(
					f'producto("{row["nombre"]}","{categoria}","{usado}",{precio},"{tamanio}","{color}","{marca}","{edad}").\n')
				prolog.write(
					f'producto("{row["nombre"]}","{categoria2}","{usado}",{precio},"{tamanio}","{color}","{marca}","{edad}").\n')
	prolog.close()


def run():
	productos()
	categorias()
	marcas()
	colores()
	tamanios()
	edades()
	economico()
	precio()
	usado()
	producto_completo()

if __name__ == '__main__':
	run()
