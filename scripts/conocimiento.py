import csv
from scraper import normalize_text, MARCAS, COLORES, TAMANIOS, EDADES


def productos():
	f = open('../data/lookups/productos.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: producto\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Productos\n')
	with(open('../data/productos.csv', 'r')) as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if not ((row['nombre'] == '') or ('otros' in row['nombre'])):
				f.write(f'    - {row["nombre"]}\n')
				prolog.write(f'producto("{row["nombre"]}").\n')

	f.close()
	prolog.close()


def categorias():
	f = open('../data/lookups/categorias.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: categoria\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Categorias\n')
	categorias = set()
	with(open('../data/productos.csv', 'r')) as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if not ((row['subcategoria'] == '') or ('otros' in row['subcategoria'])):
				categorias.add(row['subcategoria'])
			categorias.add(row['categoria principal'])

	for categoria in categorias:
		f.write(f'    - {categoria}\n')
		prolog.write(f'categoria("{categoria}").\n')

	f.close()
	prolog.close()


def marcas():
	f = open('../data/lookups/marcas.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: marca\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Marcas\n')

	for marca in MARCAS:
		f.write(f'    - {normalize_text(marca)}\n')
		prolog.write(f'marca("{normalize_text(marca)}").\n')

	f.close()
	prolog.close()


def colores():
	f = open('../data/lookups/colores.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: color\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Colores\n')

	for color in COLORES:
		f.write(f'    - {normalize_text(color)}\n')
		prolog.write(f'color("{normalize_text(color)}").\n')

	f.close()
	prolog.close()


def tamanios():
	f = open('../data/lookups/tamanios.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: tamanio\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Tamaños\n')

	for tamanio in TAMANIOS:
		f.write(f'    - {normalize_text(tamanio)}\n')
		prolog.write(f'tamanio("{normalize_text(tamanio)}").\n')

	f.close()
	prolog.close()


def edades():
	f = open('../data/lookups/edades.yml', 'w', encoding='utf-8')
	f.write('version: "3.1"\n')
	f.write('nlu:\n')
	f.write('- lookup: edad\n')
	f.write('  examples: |\n')

	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Edades\n')

	for edad in EDADES:
		f.write(f'    - {normalize_text(edad)}\n')
		prolog.write(f'edad("{normalize_text(edad)}").\n')

	f.close()
	prolog.close()


def economico():
	prolog = open('../prolog/conocimiento.pl', 'a', encoding='utf-8')
	prolog.write('%% Economicos\n')

	with open('../data/productos.csv', 'r', encoding='utf-8') as csv_file:
		reader = csv.DictReader(csv_file)
		for row in reader:
			if row['economico'] == 'true':
				prolog.write(f'economico("{row["nombre"]}").\n')

	prolog.close()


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
					f'producto("{row["nombre"]}","{categoria}",{usado},{precio},{tamanio},{color},{marca},{edad}).\n')
				prolog.write(
					f'producto("{row["nombre"]}","{categoria2}",{usado},{precio},{tamanio},{color},{marca},{edad}).\n')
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


if __name__ == '__main__':
	producto_completo()
