import sys
import os
import msvcrt
from cluster import DBSCAN
from visualize import plot_clusters


def clear():
	if os.name == 'nt':
		os.system('cls')
	else:
		os.system('clear')


def pause(msg='Press any key to return...'):
	try:
		print()
		print(msg)
		#For Windows systems
		msvcrt.getch()
	#Except for non-Windows systems
	except Exception:
		input('\nPress Enter to continue...')


def load_data(path):
	data = []
	with open(path, 'r', encoding='utf-8') as f:
		for line in f:
			line = line.strip()
			if not line or line.startswith('#'):
				continue
			parts = line.split()
			if len(parts) >= 2:
				try:
					x = float(parts[0])
					y = float(parts[1])
					data.append([x, y])
				except ValueError:
					continue
	return data


def main():
	script_dir = os.path.dirname(os.path.abspath(__file__))
	data_path = os.path.join(script_dir, 'data.txt')

	data = []
	labels = None
	eps = 0.8
	min_samples = 5

	while True:
		clear()
		print('====== Clustering Analysis System ======')
		print('1. Load data')
		print('2. Set clustering parameters')
		print('3. Run clustering')
		print('4. Show clustering results')
		print('5. Plot clustering')
		print('0. Exit')
		choice = input('Enter choice: ').strip()

		if choice == '1':
			if not os.path.exists(data_path):
				print('data.txt not found. Make sure the file exists in the script directory.')
				pause()
				continue
			data = load_data(data_path)
			print()
			print(f'Loaded {len(data)} data points.')
			pause()

		elif choice == '2':
			print('Note: DBSCAN uses `eps` and `min_samples` parameters.')
			try:
				eps = float(input(f'Enter eps (current {eps}): ').strip() or eps)
				min_samples = int(input(f'Enter min_samples (current {min_samples}): ').strip() or min_samples)
				print(f'Set eps={eps}, min_samples={min_samples}')
			except ValueError:
				print('Invalid input; keeping previous settings.')
				pause()
			else:
				pause()

		elif choice == '3':
			if not data:
				print('Please load data first (option 1).')
				pause()
				continue
			db = DBSCAN(eps=eps, min_samples=min_samples)
			labels = db.fit(data)
			print('Clustering completed.')
			pause()

		elif choice == '4':
			if labels is None:
				print('Clustering not performed yet; please run option 3 first.')
				pause()
				continue
			# summarize cluster info
			from collections import Counter
			cnt = Counter(labels)
			num_clusters = len([k for k in cnt.keys() if k != -1])
			print(f'Number of clusters (excluding noise): {num_clusters}')
			for k, v in sorted(cnt.items()):
				name = 'Noise' if k == -1 else f'Cluster {k}'
				print(f'{name}: {v} points')
			pause()

		elif choice == '5':
			if labels is None:
				print('Clustering not performed yet; please run option 3 first.')
				pause()
				continue
			plot_clusters(data, labels)
			pause()

		elif choice == '0':
			print('Exit.')
			break

		else:
			print('Invalid option, please try again.')
			pause()


if __name__ == '__main__':
	try:
		main()
	except KeyboardInterrupt:
		print('\nUser interrupted, exiting.')
