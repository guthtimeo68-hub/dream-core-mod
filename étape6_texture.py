import os, zlib, struct

def w(p, c):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f: f.write(c)

def png(p, width, height, rows):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    raw = b"".join(b"\x00" + b"".join(bytes(rgba) for rgba in row) for row in rows)
    chk = lambda t, d: struct.pack("!I", len(d)) + t + d + struct.pack("!I", zlib.crc32(t + d) & 0xffffffff)
    with open(p, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chk(b"IHDR", struct.pack("!IIBBBBB", width, height, 8, 6, 0, 0, 0)) + chk(b"IDAT", zlib.compress(raw)) + chk(b"IEND", b""))

def grid16(c1, c2, pat):
    out = []
    for y in range(16):
        row = []
        for x in range(16):
            if pat == "checker": row.append(c1 if ((x // 4 + y // 4) % 2 == 0) else c2)
            elif pat == "tile": row.append(c2 if (x in (0, 8) or y in (0, 8)) else c1)
            elif pat == "stripes": row.append(c2 if (x % 4 == 0) else c1)
            elif pat == "dots": row.append(c2 if ((x + y) % 3 == 0) else c1)
            elif pat == "item":
                d = (x - 7.5)**2 + (y - 7.5)**2
                row.append(c2 if d < 16 else (c1 if d < 36 else (0, 0, 0, 0)))
            else: row.append(c2 if (x in (0, 15) or y in (0, 15)) else c1)
        out.append(row)
    return out

def tex64x32(c1, c2, noise=False):
    out = []
    for y in range(32):
        row = []
        for x in range(64):
            if noise: row.append((240, 240, 240, 255) if ((x * 7 + y * 13) % 3 == 0) else (20, 20, 25, 255))
            else: row.append(c2 if (y < 8 and 8 <= x <= 15) else c1)
        out.append(row)
    return out

blocks = {
    "vivid_grass": ((50,255,110,255), (255,160,220,255), "border"),
    "pool_tile_white": ((245,250,255,255), (170,220,240,255), "tile"),
    "pool_tile_blue": ((90,210,245,255), (220,248,255,255), "tile"),
    "damp_carpet": ((215,200,155,255), (195,180,135,255), "dots"),
    "yellow_wallpaper": ((245,235,150,255), (225,210,120,255), "stripes"),
    "play_plastic_red": ((255,80,100,255), (255,140,155,255), "border"),
    "play_plastic_blue": ((70,150,255,255), (140,200,255,255), "border"),
    "ball_pit_block": ((255,220,60,255), (255,90,180,255), "dots"),
    "neon_hum_block": ((255,252,220,255), (255,220,120,255), "border"),
    "missing_checker_block": ((248,0,248,255), (15,15,15,255), "checker"),
    "crt_tv": ((60,65,75,255), (140,210,255,255), "border")
}

for b, (c1, c2, pat) in blocks.items():
    w(f"src/main/resources/assets/dreamcoremod/blockstates/{b}.json", f'{{"variants":{{"":{{"model":"dreamcoremod:block/{b}"}}}}}}\n')
    w(f"src/main/resources/assets/dreamcoremod/models/block/{b}.json", f'{{"parent":"minecraft:block/cube_all","textures":{{"all":"dreamcoremod:block/{b}"}}}}\n')
    w(f"src/main/resources/assets/dreamcoremod/models/item/{b}.json", f'{{"parent":"dreamcoremod:block/{b}"}}\n')
    png(f"src/main/resources/assets/dreamcoremod/textures/block/{b}.png", 16, 16, grid16(c1, c2, pat))

items = {
    "starlight_pillow": ((255,180,220,255), (255,245,160,255)),
    "liminal_key": ((210,160,70,255), (255,230,130,255)),
    "arcade_ticket": ((255,210,60,255), (255,120,60,255)),
    "rotary_phone": ((240,140,180,255), (255,255,255,255)),
    "cracked_mirror": ((180,235,255,255), (255,255,255,255)),
    "vhs_camcorder": ((50,50,60,255), (255,60,60,255)),
    "portable_neon": ((255,250,190,255), (140,240,255,255)),
    "gummy_star": ((120,235,255,255), (255,150,230,255)),
    "pastel_juice_box": ((170,255,210,255), (255,170,220,255))
}

for it, (c1, c2) in items.items():
    w(f"src/main/resources/assets/dreamcoremod/models/item/{it}.json", f'{{"parent":"minecraft:item/generated","textures":{{"layer0":"dreamcoremod:item/{it}"}}}}\n')
    png(f"src/main/resources/assets/dreamcoremod/textures/item/{it}.png", 16, 16, grid16(c1, c2, "item"))

for eg in ["the_watcher_spawn_egg", "cloud_jelly_spawn_egg", "faceless_mannequin_spawn_egg", "static_stalker_spawn_egg", "smiley_balloon_spawn_egg"]:
    w(f"src/main/resources/assets/dreamcoremod/models/item/{eg}.json", '{"parent":"minecraft:item/template_spawn_egg"}\n')

png("src/main/resources/assets/dreamcoremod/textures/entity/the_watcher.png", 64, 32, tex64x32((15,15,20,255), (255,255,255,255)))
png("src/main/resources/assets/dreamcoremod/textures/entity/cloud_jelly.png", 64, 32, tex64x32((255,175,215,220), (220,250,255,255)))
png("src/main/resources/assets/dreamcoremod/textures/entity/faceless_mannequin.png", 64, 32, tex64x32((245,242,235,255), (210,195,170,255)))
png("src/main/resources/assets/dreamcoremod/textures/entity/static_stalker.png", 64, 32, tex64x32((30,30,30,255), (240,240,240,255), True))
png("src/main/resources/assets/dreamcoremod/textures/entity/smiley_balloon.png", 64, 32, tex64x32((255,225,40,255), (20,20,20,255)))

lang = """{
  "creativetab.dreamcore_tab": "Dreamcore Mod",
  "block.dreamcoremod.vivid_grass": "Herbe Saturée",
  "block.dreamcoremod.pool_tile_white": "Carrelage de Piscine Blanc",
  "block.dreamcoremod.pool_tile_blue": "Carrelage de Piscine Bleu",
  "block.dreamcoremod.damp_carpet": "Moquette Humide",
  "block.dreamcoremod.yellow_wallpaper": "Papier Peint Jaune",
  "block.dreamcoremod.play_plastic_red": "Plastique de Jeu Rouge",
  "block.dreamcoremod.play_plastic_blue": "Plastique de Jeu Bleu",
  "block.dreamcoremod.ball_pit_block": "Bloc Piscine à Boules",
  "block.dreamcoremod.neon_hum_block": "Bloc Néon Bourdonnant",
  "block.dreamcoremod.missing_checker_block": "Bloc Damier Manquant",
  "block.dreamcoremod.crt_tv": "Téléviseur Cathodique",
  "item.dreamcoremod.starlight_pillow": "Oreiller en Plumes d'Étoile",
  "item.dreamcoremod.liminal_key": "Clé Rouillée",
  "item.dreamcoremod.arcade_ticket": "Ticket d'Arcade Doré",
  "item.dreamcoremod.rotary_phone": "Téléphone à Cadran",
  "item.dreamcoremod.cracked_mirror": "Miroir Fêlé",
  "item.dreamcoremod.vhs_camcorder": "Caméscope VHS",
  "item.dreamcoremod.portable_neon": "Lanterne Néon Portable",
  "item.dreamcoremod.gummy_star": "Bonbon Étoile",
  "item.dreamcoremod.pastel_juice_box": "Brique de Jus Pastel",
  "entity.dreamcoremod.the_watcher": "Le Veilleur",
  "entity.dreamcoremod.cloud_jelly": "Méduse de Nuage",
  "entity.dreamcoremod.faceless_mannequin": "Mannequin Sans Visage",
  "entity.dreamcoremod.static_stalker": "Ombre d'Écran",
  "entity.dreamcoremod.smiley_balloon": "Ballon Souriant",
  "item.dreamcoremod.the_watcher_spawn_egg": "Œuf de Veilleur",
  "item.dreamcoremod.cloud_jelly_spawn_egg": "Œuf de Méduse de Nuage",
  "item.dreamcoremod.faceless_mannequin_spawn_egg": "Œuf de Mannequin Sans Visage",
  "item.dreamcoremod.static_stalker_spawn_egg": "Œuf d'Ombre d'Écran",
  "item.dreamcoremod.smiley_balloon_spawn_egg": "Œuf de Ballon Souriant"
}
"""
w("src/main/resources/assets/dreamcoremod/lang/fr_fr.json", lang)
w("src/main/resources/assets/dreamcoremod/lang/en_us.json", lang)

print("ETAPE 6 TERMINEE : Tout ton mod Dreamcore XXL est 100 % pret a compiler en .jar !")

