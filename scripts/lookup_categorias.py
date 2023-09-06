import csv

def run():
	f = open('../data/lookups/categorias.yml', 'w')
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


if __name__ == '__main__':
	run()
