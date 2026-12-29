# 3D-Bilder

Gerendert mit Blender 5.3 als Python-Modul (Cycles, CPU). Ein Bild braucht je nach Größe ein bis acht Minuten.

```bash
cd firstwerk/3d
python3.13 -m venv .venv && . .venv/bin/activate
pip install bpy numpy pillow fonttools brotli
python -c "from fontTools.ttLib import TTFont as T; f=T('../assets/fonts/sgx.woff2'); f.flavor=None; f.save('sgx.ttf')"

mkdir -p out
python abstieg.py . d 100 40 out/F_d.png                # Startbild Desktop, "m" für mobil
python schichten.py . 5 100 32 out/F_L5.png             # Dachaufbau, Lage 0 (innen) bis 5 (Ziegel)
python haus.py . mat_schiefer 100 40 out/F_mat_schiefer.png
python huegel.py                                        # Landschaft und Wolken
python export.py out                                    # schreibt WebP nach assets/img
```

Argumente: Ordner der Skripte, Motiv, Größe in Prozent, Strahlen pro Bildpunkt, Ziel und bei `haus.py` wahlweise ein Ausschnitt `x0,y0,x1,y1`.

Motive in `haus.py`: `mat_schiefer`, `mat_ziegel`, `mat_biber`, `mat_zink`, `mat_kupfer`, `alt`, `neu`, `p1` bis `p4`, `pat0` bis `pat4`, `first`.

Detailbilder:

```bash
python haus.py . alt 200 40 out/F_alt-detail.png .42,.12,.78,.66
python haus.py . p2 250 40 out/F_schieferwand.png .40,.50,.833,.847
```
