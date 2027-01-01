"""Simplified turbine blade inside the unit cube (x: chord, y: thickness, z: span)."""
import numpy as np

def half_thickness(x):
    return 1.2 * (0.2969*np.sqrt(x) - 0.1260*x - 0.3516*x**2 + 0.2843*x**3 - 0.1036*x**4)

def camber(x):
    return 0.5 + 0.1*np.sin(np.pi*x)

def interior(n, rng):
    """Random points inside the blade."""
    x, s, z = rng.random(n), rng.uniform(-1, 1, n), rng.random(n)
    return np.stack([x, camber(x) + s*half_thickness(x), z], 1)

def surface(n, rng):
    """Random points on the two blade faces and the two end caps."""
    p = interior(n, rng)
    x = p[:, 0]
    side = rng.choice([-1.0, 1.0], n)
    faces = rng.random(n) < 0.8
    p[faces, 1] = (camber(x) + side*half_thickness(x))[faces]
    p[~faces, 2] = rng.integers(0, 2, (~faces).sum())
    return p

def mesh(nx=30, nz=20):
    """Vertices and triangles for the dashboard."""
    x, z = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, nz), indexing="ij")
    verts = np.concatenate([np.stack([x, camber(x) + s*half_thickness(x), z], -1).reshape(-1, 3)
                            for s in (1, -1)])
    faces, m = [], nx*nz
    for o in (0, m):
        for i in range(nx-1):
            for j in range(nz-1):
                a = o + i*nz + j
                faces += [[a, a+nz, a+1], [a+1, a+nz, a+nz+1]]
    for j in (0, nz-1):
        for i in range(nx-1):
            a, b = i*nz + j, (i+1)*nz + j
            faces += [[a, b, a+m], [b, b+m, a+m]]
    return verts, np.array(faces)
