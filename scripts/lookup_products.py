import csv


def run():
	f = open('../data/lookups/productos.yml', 'w')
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


if __name__ == '__main__':
	run()
