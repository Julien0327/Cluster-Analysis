import numpy as np


class DBSCAN:
    """Simple DBSCAN implementation.

    Parameters
    ----------
    eps : float
        Neighborhood radius.
    min_samples : int
        Minimum number of points required to form a dense region.
    """

    def __init__(self, eps=0.5, min_samples=5):
        self.eps = eps
        self.min_samples = min_samples

    def fit(self, X):
        """Fit DBSCAN to data X and return cluster labels.

        Labels of -1 indicate noise.
        """
        X = np.asarray(X, dtype=float)
        n = X.shape[0]
        labels = np.full(n, -1, dtype=int)
        visited = np.zeros(n, dtype=bool)
        cluster_id = 0

        def region_query(idx):
            # Return indices of all points within eps radius (including self)
            dif = X - X[idx]
            dist = np.sqrt((dif ** 2).sum(axis=1))
            return np.where(dist <= self.eps)[0]

        for i in range(n):
            if visited[i]:
                continue
            visited[i] = True
            neighbors = region_query(i)
            if neighbors.size < self.min_samples:
                labels[i] = -1  # mark as noise (temporary)
            else:
                # create new cluster
                stack = list(neighbors)
                labels[stack[0]] = cluster_id
                # mark all directly density-reachable points
                for idx in stack:
                    labels[idx] = cluster_id

                # expand cluster
                j = 0
                while j < len(stack):
                    point = stack[j]
                    if not visited[point]:
                        visited[point] = True
                        neigh2 = region_query(point)
                        if neigh2.size >= self.min_samples:
                            # add new neighbors to expansion list
                            for nb in neigh2:
                                if nb not in stack:
                                    stack.append(nb)
                    if labels[point] == -1:
                        labels[point] = cluster_id
                    j += 1

                cluster_id += 1

        return labels.tolist()
