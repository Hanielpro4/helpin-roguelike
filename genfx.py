import numpy as np
from PIL import Image, ImageFilter
N = 128
y, x = np.mgrid[0:N, 0:N].astype(np.float32)
cx = cy = (N - 1) / 2
dx = (x - cx) / (N / 2); dy = (y - cy) / (N / 2)
r = np.sqrt(dx*dx + dy*dy)
ang = np.arctan2(dy, dx)
rng = np.random.RandomState(7)

def noise(scale, seed):
    rs = np.random.RandomState(seed)
    g = rs.rand(scale + 1, scale + 1).astype(np.float32)
    im = Image.fromarray((g * 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)
    return np.asarray(im).astype(np.float32) / 255

def save(name, rgb, a):
    a = np.clip(a, 0, 1)
    rgb = np.clip(rgb, 0, 1)
    out = np.dstack([rgb, a])
    Image.fromarray((out * 255).astype(np.uint8), "RGBA").save("helping_roguelike/assets/textures/%s.png" % name)

# ---- fuego: gota de llama con núcleo blanco-amarillo y borde naranja ----
n = noise(6, 1) * 0.6 + noise(12, 2) * 0.4
fy = (dy + 0.15)                       # llama alargada hacia arriba
rr = np.sqrt((dx * 1.25) ** 2 + (np.where(fy < 0, fy * 0.8, fy * 1.35)) ** 2)
rr = rr + (n - 0.5) * 0.35 * (1 - np.clip(-dy, 0, 1) * 0.3)
core = np.clip(1 - rr / 0.95, 0, 1) ** 1.2
heat = np.clip(core * 2.4, 0, 1)
fire_rgb = np.dstack([np.ones_like(heat),
                      0.22 + 0.78 * heat ** 0.9,
                      0.9 * np.clip((heat - 0.55) / 0.45, 0, 1)])
save("fx_fire", fire_rgb, np.clip(core * 1.6, 0, 1) ** 0.8)

# ---- hielo: cristal de 6 puntas con brillo celeste ----
arms = np.abs(np.cos(ang * 3.0))                       # 6 brazos
spike = np.clip(1 - r / (0.30 + 0.70 * arms ** 6), 0, 1) ** 1.3
arms2 = np.abs(np.cos((ang + np.pi / 6) * 3.0))
spike2 = np.clip(1 - r / (0.14 + 0.38 * arms2 ** 8), 0, 1) ** 1.3
glow = np.clip(1 - r / 0.65, 0, 1) ** 2.2
a = np.clip(spike + spike2 * 0.8 + glow * 0.75, 0, 1)
ice_rgb = np.dstack([0.55 + 0.45 * a, 0.80 + 0.20 * a, np.ones_like(a)])
save("fx_ice", ice_rgb, a)

# ---- electricidad: chispa con rayos irregulares ----
rays = np.abs(np.cos(ang * 4.0 + noise(5, 3) * 2.2)) ** 14
star = np.clip(1 - r / (0.18 + 0.82 * rays), 0, 1) ** 1.1
halo = np.clip(1 - r / 0.55, 0, 1) ** 2.4
core = np.clip(1 - r / 0.20, 0, 1) ** 1.5
a = np.clip(star * 0.9 + halo * 0.7 + core, 0, 1)
el_rgb = np.dstack([0.35 + 0.65 * core, 0.70 + 0.30 * np.clip(a, 0, 1), np.ones_like(a)])
save("fx_elec", el_rgb, a)

# ---- chispa suave (brasas, destellos) ----
g = np.clip(1 - r, 0, 1) ** 2.2
spark_rgb = np.dstack([np.ones_like(g), 0.75 + 0.25 * g, 0.45 + 0.55 * g ** 2])
save("fx_spark", spark_rgb, g)
print("ok")
