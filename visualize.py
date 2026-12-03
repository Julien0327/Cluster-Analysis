import os
import msvcrt
import matplotlib.pyplot as plt
import numpy as np


def clear():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


def pause(msg='Press any key to return...'):
    try:
        print(msg)
        msvcrt.getch()
    except Exception:
        input('Press Enter to continue...')


def plot_clusters(X, labels, save_path=None):
    X = np.array(X)
    labels = np.array(labels)
    unique = sorted(set(labels))
    # Handle noise (-1) separately
    colors = plt.cm.get_cmap('tab20', max(1, len(unique)))

    plt.figure(figsize=(7, 5))
    for lbl in unique:
        mask = labels == lbl
        if lbl == -1:
            plt.scatter(X[mask, 0], X[mask, 1], c='k', marker='x', label='Noise')
        else:
            plt.scatter(X[mask, 0], X[mask, 1], color=colors(lbl % 20), label=f'Cluster {lbl}')

    plt.title('DBSCAN Clustering Results')
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.legend()
    plt.tight_layout()
    if save_path:
        plt.savefig(save_path, dpi=150)
        print(f'Saved image to {save_path}')
    plt.show()


if __name__ == '__main__':
    # small test (only when running this script directly)
    X = [[1, 1], [1.1, 0.9], [5, 5], [5.1, 5.2], [9, 1], [8.9, 1.2]]
    labels = [0, 0, 1, 1, 2, 2]
    plot_clusters(X, labels)
    pause()
