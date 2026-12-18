"""Research-card renders for the website.

Every image is built from atomic coordinates (ASE / RDKit) and ray-traced with
POV-Ray in a ball-and-stick, CPK/Jmol-coloured style on a white background,
then trimmed and centred on a 1600x900 (16:9) canvas.

Usage (needs ase, rdkit, scipy, pillow and povray + povray-includes):
    python render_all.py OUTDIR [--mil68 path/to/MIL-68-In.cif] [--only name,...]

Structures
  sac_cn      heptazine g-C3N4 (a = 7.134 A, C-N 1.373 A) with one Ni atom in the
              six-fold N pore and an H atom above it (illustrative adsorbate).
  nanocage    B12N12 (B-N 1.45 A) and Ca12O12 (Ca-O 2.20 A) truncated-octahedral cages,
              drawn to the same scale.
  perovskite  cubic SrTiO3 (Pm-3m, a = 3.905 A) unit cell, Ti at the centre, one O
              vacancy shown as a translucent sphere.
  pt111_h     Pt(111) 6x6x3 slab (a = 3.924 A) with H in fcc hollows (0.93 A height).
  il_mof      MIL-68(In) viewed down the channel axis with [BMIM][BF4] ion pairs
              placed (non-overlapping, random orientation) in the hexagonal channels.
              Guest placement is illustrative, not a simulated configuration.
  membrane    graphene-oxide bilayer (epoxy and hydroxyl groups) with water and
              Na+/Cl- ions in an 8 A gallery; illustrative nanofiltration channel.
"""
import argparse, os, subprocess
from itertools import permutations, product

import numpy as np
from PIL import Image, ImageChops
from scipy.spatial import cKDTree
from ase import Atoms
from ase.build import fcc111, add_adsorbate, graphene
from ase.data import atomic_numbers
from ase.data.colors import jmol_colors
from ase.io import read, write

RAD = {'H': 0.25, 'B': 0.40, 'C': 0.38, 'N': 0.37, 'O': 0.37, 'F': 0.34, 'Na': 0.55,
       'Cl': 0.55, 'Ca': 0.55, 'Sr': 0.62, 'Ti': 0.42, 'Ni': 0.50, 'Pt': 1.30, 'In': 0.55}
POV_INC = '/usr/share/povray-3.7/include'


def bonds(atoms, rules):
    """ASE bond pairs for element pairs closer than rules[(a, b)] (A)."""
    sy = np.array(atoms.get_chemical_symbols())
    tree = cKDTree(atoms.positions)
    out = []
    for i, j in tree.query_pairs(max(rules.values())):
        d = rules.get((sy[i], sy[j])) or rules.get((sy[j], sy[i]))
        if d and np.linalg.norm(atoms.positions[i] - atoms.positions[j]) < d:
            out.append((i, j, np.zeros(3, int)))
    return out


def render(atoms, outdir, name, rotation, rules, radii=None, transmit=None,
           cam_dist=60.0, fill=0.88, size=(1600, 900)):
    atoms = atoms.copy()
    atoms.pbc = False
    atoms.cell = np.zeros((3, 3))
    radii = radii or [RAD.get(s, 0.4) for s in atoms.get_chemical_symbols()]
    work = os.path.join(outdir, '_pov')
    os.makedirs(work, exist_ok=True)
    write(os.path.join(work, name + '.pov'), atoms, format='pov', rotation=rotation,
          radii=radii, colors=[jmol_colors[n] for n in atoms.numbers],
          povray_settings=dict(canvas_width=1800, canvas_height=None, background='White',
                               transparent=False, camera_type='perspective',
                               camera_dist=cam_dist, bondatoms=bonds(atoms, rules),
                               bondlinewidth=0.14, celllinewidth=0.0,
                               textures=['ase3'] * len(atoms), transmittances=transmit,
                               area_light=[(2., 3., 40.), 'White', .7, .7, 4, 4],
                               depth_cueing=False))
    r = subprocess.run(['povray', name + '.ini', '+L' + POV_INC, '+A0.05', '+R4', '-D'],
                       cwd=work, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr[-1500:])
    im = Image.open(os.path.join(work, name + '.png')).convert('RGB')
    im = im.crop(ImageChops.difference(im, Image.new('RGB', im.size, 'white')).getbbox())
    W, H = size
    s = min(W * fill / im.width, H * fill / im.height)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    canvas = Image.new('RGB', size, 'white')
    canvas.paste(im, ((W - im.width) // 2, (H - im.height) // 2))
    path = os.path.join(outdir, name + '.png')
    canvas.save(path, optimize=True)
    return path


# ---------------------------------------------------------------- structures
def g_c3n4(d=1.373, n=3):
    """Heptazine g-C3N4 cell from a 3x3 honeycomb: remove one A site and its 3 B
    neighbours; A sublattice = N, B sublattice = C -> C6N8, a = 3*sqrt(3)*d."""
    a = np.sqrt(3) * d
    a1, a2 = a * np.array([1, 0, 0]), a * np.array([0.5, np.sqrt(3) / 2, 0])
    A, B = [], []
    for i, j in product(range(n), range(n)):
        o = i * a1 + j * a2
        A.append(o)
        B.append(o + (a1 + a2) / 3)
    A, B = np.array(A), np.array(B)
    cell = np.array([n * a1, n * a2, [0, 0, 20.0]])
    rem_a = A[0]
    dists = [np.min([np.linalg.norm(b - rem_a - (p * cell[0] + q * cell[1]))
                     for p, q in product((-1, 0, 1), repeat=2)]) for b in B]
    keepB = np.array(dists) > d * 1.1
    pos = np.vstack([A[1:], B[keepB]])
    sym = ['N'] * (len(A) - 1) + ['C'] * int(keepB.sum())
    at = Atoms(sym, positions=pos + [0, 0, 10], cell=cell, pbc=[1, 1, 0])
    return at, rem_a + [0, 0, 10]


def sac_on_cn():
    cell, pore = g_c3n4()
    sheet = cell.repeat((4, 4, 1))
    centre = pore + 1.5 * cell.cell[0] + 1.5 * cell.cell[1]
    # pick the pore image nearest the middle of the 4x4 sheet
    mid = (sheet.cell[0] + sheet.cell[1]) / 2
    best = min((pore + p * cell.cell[0] + q * cell.cell[1] for p, q in product(range(4), repeat=2)),
               key=lambda c: np.linalg.norm(c - mid))
    sheet += Atoms('NiH', positions=[best + [0, 0, 0.35], best + [0, 0, 1.85]])
    sheet.pbc = False
    # circular patch, then prune dangling atoms
    keep = np.linalg.norm(sheet.positions[:, :2] - best[:2], axis=1) < 13.5
    sheet = sheet[keep]
    for _ in range(4):
        t = cKDTree(sheet.positions)
        deg = np.array([len(t.query_ball_point(p, 1.6)) - 1 for p in sheet.positions])
        k = (deg >= 2) | np.isin(sheet.get_chemical_symbols(), ['Ni', 'H'])
        if k.all():
            break
        sheet = sheet[k]
    return sheet


def cage(el1, el2, bond):
    """Truncated octahedron (permutations of (0, +-1, +-2)) with edge = bond."""
    v = set()
    for p in permutations((0, 1, 2)):
        for s in product((1, -1), repeat=3):
            v.add(tuple(np.array(p) * np.array(s)))
    v = np.array(sorted(v), float) * bond / np.sqrt(2)
    t = cKDTree(v)
    nb = {i: [j for j in t.query_ball_point(v[i], bond * 1.05) if j != i] for i in range(len(v))}
    col = {0: 0}
    stack = [0]
    while stack:
        i = stack.pop()
        for j in nb[i]:
            if j not in col:
                col[j] = 1 - col[i]
                stack.append(j)
    return Atoms([el1 if col[i] == 0 else el2 for i in range(len(v))], positions=v)


def perovskite(a=3.905):
    frac = [(x, y, z) for x, y, z in product((0, 1), repeat=3)]
    sym = ['Sr'] * 8 + ['Ti']
    pos = [np.array(f) * a for f in frac] + [np.array([.5, .5, .5]) * a]
    for f in [(.5, .5, 0), (.5, .5, 1), (.5, 0, .5), (.5, 1, .5), (0, .5, .5), (1, .5, .5)]:
        sym.append('O')
        pos.append(np.array(f) * a)
    at = Atoms(sym, positions=pos)
    tr = [0.0] * len(at)
    tr[sym.index('O') + 1] = 0.75   # O at (.5,.5,1): vacancy shown translucent
    return at, tr


def pt_h():
    slab = fcc111('Pt', size=(6, 6, 3), a=3.924, vacuum=8)
    for off in [(0.5, 0.5), (2.5, 1.5), (3.5, 3.5), (1.5, 3.5), (4.5, 0.5), (4.5, 2.5)]:
        add_adsorbate(slab, 'H', 0.93, 'fcc', offset=off)
    return slab


def rdkit_mol(smiles, seed=7):
    from rdkit import Chem
    from rdkit.Chem import AllChem
    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    AllChem.EmbedMolecule(m, randomSeed=seed)
    AllChem.MMFFOptimizeMolecule(m)
    return Atoms([x.GetSymbol() for x in m.GetAtoms()], positions=m.GetConformer().GetPositions())


def il_in_mof(cif):
    mil = read(cif)
    mil = mil[[s != 'N' for s in mil.get_chemical_symbols()]]   # drop N2 guest in the CIF
    sup = mil.repeat((2, 5, 5))
    ahat = mil.cell[0] / np.linalg.norm(mil.cell[0])
    e1 = mil.cell[1] - ahat * (mil.cell[1] @ ahat); e1 /= np.linalg.norm(e1)
    e2 = np.cross(ahat, e1)
    proj = lambda X: np.c_[X @ e1, X @ e2]
    Q = proj(sup.positions); tQ = cKDTree(Q)
    mid = proj(((sup.cell[1] + sup.cell[2]) / 2)[None])[0]
    grid = np.array([mid + [u, v] for u in np.linspace(-11, 11, 89) for v in np.linspace(-11, 11, 89)])
    dist, _ = tQ.query(grid)
    c0 = grid[np.argmax(dist)]
    pb, pc = proj(mil.cell[1:3])
    cents = [c0 + i * pb + j * pc for i in range(-2, 3) for j in range(-2, 3)]
    cents = [c for c in cents if tQ.query(c)[0] > 7.5]
    bmim, bf4 = rdkit_mol('CCCCn1cc[n+](C)c1'), rdkit_mol('F[B-](F)(F)F')
    rng = np.random.default_rng(5)
    L = np.linalg.norm(sup.cell[0])
    tF = cKDTree(sup.positions)
    guests = []
    for c in cents:
        for k, x in enumerate([0.22, 0.45, 0.70, 0.90]):
            mol = bmim if k % 2 == 0 else bf4
            for _ in range(800):
                r, th = 4.0 * np.sqrt(rng.uniform()), rng.uniform(0, 2 * np.pi)
                p = ahat * x * L + e1 * (c[0] + r * np.cos(th)) + e2 * (c[1] + r * np.sin(th))
                g = mol.copy(); g.translate(-g.get_center_of_mass())
                g.rotate(rng.uniform(0, 360), rng.normal(size=3)); g.translate(p)
                ok = tF.query(g.positions)[0].min() > 2.6
                if ok and guests:
                    ok = min(cKDTree(h.positions).query(g.positions)[0].min() for h in guests) > 2.5
                if ok:
                    guests.append(g); break
    W, H = 26.0, 26.0 * 9 / 16
    q = Q - c0
    fw = sup[(np.abs(q[:, 0]) < W) & (np.abs(q[:, 1]) < H)]
    fw.pbc = False
    # drop small fragments left by the crop (connectivity within 2.3 A)
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    pr = np.array(list(cKDTree(fw.positions).query_pairs(2.3)))
    n, lab = connected_components(coo_matrix((np.ones(len(pr)), (pr[:, 0], pr[:, 1])),
                                             shape=(len(fw), len(fw))), directed=False)
    fw = fw[np.bincount(lab)[lab] >= 14]
    scene = fw.copy()
    for g in guests:
        if np.all(np.abs(proj(g.get_center_of_mass()[None])[0] - c0) < [W - 3, H - 3]):
            scene += g
    R = np.vstack([e1, e2, ahat])
    scene.positions = scene.positions @ R.T
    return scene


def go_membrane(seed=4):
    rng = np.random.default_rng(seed)
    g = graphene(size=(9, 5, 1), vacuum=0)          # hexagonal cell, a = 2.46 A
    g = g.repeat((1, 1, 1)); g.pbc = False
    layers = []
    for z0, sgn in [(0.0, 1), (8.0, -1)]:
        sheet = g.copy(); sheet.positions[:, 2] = z0
        add = []
        C = sheet.positions
        t = cKDTree(C)
        used = set()
        for i in rng.permutation(len(C))[: int(0.22 * len(C))]:
            if i in used:
                continue
            nb = [j for j in t.query_ball_point(C[i], 1.5) if j != i and j not in used]
            if rng.uniform() < 0.5 and nb:          # epoxide over a C-C bond
                j = nb[0]
                add.append(('O', (C[i] + C[j]) / 2 + [0, 0, sgn * 1.27]))
                used |= {i, j}
            else:                                   # hydroxyl on one C
                add.append(('O', C[i] + [0, 0, sgn * 1.43]))
                add.append(('H', C[i] + [0.55, 0.55, sgn * 2.10]))
                used.add(i)
        sheet += Atoms([a for a, _ in add], positions=[p for _, p in add])
        layers.append(sheet)
    scene = layers[0] + layers[1]
    lo, hi = scene.positions.min(0), scene.positions.max(0)
    water = Atoms('OHH', positions=[[0, 0, 0], [0.757, 0.586, 0], [-0.757, 0.586, 0]])
    tS = cKDTree(scene.positions)
    placed = []
    ions = [('Na', None), ('Cl', None), ('Na', None)]
    for _ in range(4000):
        p = np.array([rng.uniform(lo[0] + 2, hi[0] - 2), rng.uniform(lo[1] + 2, hi[1] - 2),
                      rng.uniform(2.6, 5.4)])
        gap = 7.0 if len(placed) < 3 else 2.8           # keep the ions well apart
        if tS.query(p)[0] < 2.6 or any(np.linalg.norm(p - q) < gap for q in placed):
            continue
        placed.append(p)
        if len(placed) >= 26:
            break
    for k, p in enumerate(placed):
        if k < len(ions):
            scene += Atoms(ions[k][0], positions=[p])
        else:
            w = water.copy(); w.rotate(rng.uniform(0, 360), rng.normal(size=3)); w.translate(p)
            scene += w
    return scene


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('outdir')
    ap.add_argument('--mil68')
    ap.add_argument('--only')
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    only = set(a.only.split(',')) if a.only else None
    want = lambda n: only is None or n in only
    if want('sac_cn'):
        print(render(sac_on_cn(), a.outdir, 'sac_cn', '-62x,0y,15z',
                     {('C', 'N'): 1.6, ('Ni', 'N'): 2.6, ('Ni', 'H'): 1.7}, fill=0.9))
    if want('nanocage'):
        b = cage('B', 'N', 1.45); o = cage('Ca', 'O', 2.20)
        b.translate([-5.2, 0, 0]); o.translate([5.2, 0, 0])
        print(render(b + o, a.outdir, 'nanocage', '15x,-25y,0z',
                     {('B', 'N'): 1.6, ('Ca', 'O'): 2.4},
                     radii=[RAD[s] * 1.15 for s in (b + o).get_chemical_symbols()]))
    if want('perovskite'):
        at, tr = perovskite()
        print(render(at, a.outdir, 'perovskite', '-18x,28y,0z',
                     {('Ti', 'O'): 2.1, ('Sr', 'Sr'): 3.95},
                     radii=[RAD[s] * 1.4 for s in at.get_chemical_symbols()], transmit=tr, fill=0.8))
    if want('pt111_h'):
        print(render(pt_h(), a.outdir, 'pt111_h', '-58x,0y,8z', {('H', 'H'): 0.1},
                     radii=[0.45 if s == 'H' else 1.30 for s in pt_h().get_chemical_symbols()], fill=0.9))
    if want('il_mof') and a.mil68:
        rules = {('In', 'O'): 2.6, ('C', 'O'): 1.6, ('C', 'C'): 1.65, ('C', 'H'): 1.2,
                 ('O', 'H'): 1.1, ('B', 'F'): 1.6, ('C', 'N'): 1.6}
        print(render(il_in_mof(a.mil68), a.outdir, 'il_mof', '0x', rules, cam_dist=250.0, fill=0.96))
    if want('membrane'):
        rules = {('C', 'C'): 1.6, ('C', 'O'): 1.6, ('O', 'H'): 1.1}
        print(render(go_membrane(), a.outdir, 'membrane', '-75x,0y,0z', rules, fill=0.92))


if __name__ == '__main__':
    main()
