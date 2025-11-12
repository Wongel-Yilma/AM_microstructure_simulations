import numpy as np
from scipy.spatial import ConvexHull
from numpy.linalg import eig, inv

def fit_ellipse(pts):
    pts = pts - np.mean(pts, axis=0)

    # Get convex hull boundary points
    hull = ConvexHull(pts)
    boundary = pts[hull.vertices]

    x = boundary[:, 0]
    y = boundary[:, 1]

    D = np.vstack([x*x, x*y, y*y, x, y, np.ones_like(x)]).T
    S = D.T @ D

    C = np.zeros((6,6))
    C[0,2] = C[2,0] = 2
    C[1,1] = -1

    eigvals, eigvecs = eig(inv(S) @ C)
    a = eigvecs[:, np.argmax(eigvals.real)]

    A, B, Cc, Dd, Ee, Ff = a.real


    b = B / 2
    d = Dd / 2
    f = Ee / 2

    num = b*b - A*Cc
    x0 = (Cc*Dd - b*f) / num
    y0 = (A*f - b*Dd) / num

    # Orientation
    theta = 0.5 * np.arctan2(B, A - Cc)

    # Axes lengths
    up = 2 * (A*f*f + Cc*d*d + Ff*b*b - 2*b*d*f - A*Cc*Ff)
    down1 = (b*b - A*Cc) * ((Cc - A)*np.sqrt(1 + (4*b*b)/((A - Cc)**2)) - (Cc + A))
    down2 = (b*b - A*Cc) * ((A - Cc)*np.sqrt(1 + (4*b*b)/((A - Cc)**2)) - (Cc + A))
    a_axis = np.sqrt(abs(up / down1))
    b_axis = np.sqrt(abs(up / down2))

    eccentricity = np.sqrt(1 - (min(a_axis, b_axis)/max(a_axis, b_axis))**2)
    return (x0, y0), theta, a_axis, b_axis, eccentricity, pts

def fit_ellipse_pca(points):
    """Fit ellipse using PCA (covariance of points). Returns
       center, semi-major/minor axes, orientation (rad), eccentricity."""
    points = points - np.mean(points, axis=0)
    x = points[:,0]
    y = points[:,1]
    x0, y0 = np.mean(x), np.mean(y)
    
    # Covariance matrix of centered data
    cov = np.cov(x - x0, y - y0)
    
    # Eigen-decomposition
    eigvals, eigvecs = np.linalg.eigh(cov)
    order = np.argsort(eigvals)[::-1]
    eigvals = eigvals[order]
    eigvecs = eigvecs[:,order]
    
    # Semi-axis lengths (sqrt of eigenvalues × 2 for full width)
    a = 2*np.sqrt(eigvals[0])
    b = 2*np.sqrt(eigvals[1])
    
    # Orientation of major axis (angle of largest eigenvector)
    theta = np.arctan2(eigvecs[1,0], eigvecs[0,0])
    
    # Eccentricity
    e = np.sqrt(1 - (b**2 / a**2))
    
    return (x0, y0), a, b, theta, e, points