#!/usr/bin/env python3
"""Convierte los horarios cargados a mano (horario.csv + temporada.yml) en feeds GTFS.

Uso:
    python3 scripts/build_gtfs.py                      # todas las líneas y temporadas
    python3 scripts/build_gtfs.py roca-mdp 2026-27     # una sola temporada

Formato de horario.csv (una fila por tren, columnas de estaciones en sentido ida):
    tren       número de tren (puede quedar vacío)
    sentido    ida | vuelta
    dias       lv (lun-vie), lj (lun-jue), vi, sa, do (domingo y feriado), lu,
               o una combinación separada por "+", por ejemplo "vi+sa"
    <estación> HH:MM  hora oficial
               HH:MM~ hora estimada (no publicada)
               -      no para
    nota       texto libre
Las horas pasadas la medianoche se escriben normal (00:40); el script las convierte
al formato GTFS (24:40) siguiendo el orden de viaje.
"""
import csv, datetime as dt, io, sys, zipfile
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
LINEAS = RAIZ / "datos" / "lineas"
SALIDA = RAIZ / "salida"

AGENCIA = {
    "agency_id": "trenes-argentinos",
    "agency_name": "Trenes Argentinos",
    "agency_url": "https://www.argentina.gob.ar/transporte/trenes-argentinos",
    "agency_timezone": "America/Argentina/Buenos_Aires",
    "agency_lang": "es",
}
# código de días -> (lun, mar, mié, jue, vie, sáb, dom)
DIAS = {
    "lv": (1, 1, 1, 1, 1, 0, 0),
    "lj": (1, 1, 1, 1, 0, 0, 0),
    "lu": (1, 0, 0, 0, 0, 0, 0),
    "ma": (0, 1, 0, 0, 0, 0, 0),
    "mi": (0, 0, 1, 0, 0, 0, 0),
    "ju": (0, 0, 0, 1, 0, 0, 0),
    "vi": (0, 0, 0, 0, 1, 0, 0),
    "sa": (0, 0, 0, 0, 0, 1, 0),
    "do": (0, 0, 0, 0, 0, 0, 1),
    "ld": (1, 1, 1, 1, 1, 1, 1),
}


def mask(codigo):
    m = [0] * 7
    for c in codigo.split("+"):
        if c not in DIAS:
            sys.exit(f"Código de días desconocido: {c!r}")
        m = [a | b for a, b in zip(m, DIAS[c])]
    return tuple(m)


def hhmm(seg):
    return f"{seg // 3600:02d}:{seg % 3600 // 60:02d}:00"


def csv_bytes(campos, filas):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=campos, lineterminator="\n")
    w.writeheader()
    w.writerows(filas)
    return buf.getvalue().encode("utf-8")


def construir(linea_dir: Path, temp_dir: Path):
    linea = yaml.safe_load((linea_dir / "linea.yml").read_text(encoding="utf-8"))
    meta = yaml.safe_load((temp_dir / "temporada.yml").read_text(encoding="utf-8"))
    estaciones = list(csv.DictReader((linea_dir / "estaciones.csv").open(encoding="utf-8")))
    por_nombre = {e["nombre"]: e["stop_id"] for e in estaciones}
    desde, hasta = meta["desde"], meta["hasta"]
    feriados = sorted(f for f in meta.get("feriados", []) if desde <= f <= hasta)
    temp = temp_dir.name
    ruta_id = linea_dir.name

    trips, stop_times, servicios = [], [], {}
    for n, fila in enumerate(csv.DictReader((temp_dir / "horario.csv").open(encoding="utf-8")), start=2):
        sentido = fila["sentido"].strip()
        if sentido not in ("ida", "vuelta"):
            sys.exit(f"{temp_dir}/horario.csv fila {n}: sentido inválido {sentido!r}")
        cols = [e["nombre"] for e in estaciones]
        if sentido == "vuelta":
            cols = cols[::-1]
        paradas, previo = [], -1
        for nombre in cols:
            v = (fila.get(nombre) or "-").strip()
            if v in ("-", ""):
                continue
            est = v.endswith("~")
            h, m = map(int, v.rstrip("~").split(":"))
            seg = h * 3600 + m * 60
            while seg < previo:
                seg += 86400
            previo = seg
            paradas.append((por_nombre[nombre], seg, 0 if est else 1))
        if len(paradas) < 2:
            sys.exit(f"{temp_dir}/horario.csv fila {n}: un tren necesita al menos 2 paradas")
        dias = fila["dias"].strip()
        servicio = f"{temp}-{dias}"
        servicios[servicio] = mask(dias)
        tren = fila["tren"].strip()
        etiqueta = tren or hhmm(paradas[0][1])[:5].replace(":", "")
        trip_id = f"{temp}-{sentido}-{etiqueta}-{dias}"
        trips.append({
            "route_id": ruta_id, "service_id": servicio, "trip_id": trip_id,
            "trip_headsign": next(e["nombre"] for e in estaciones if e["stop_id"] == paradas[-1][0]),
            "trip_short_name": tren, "direction_id": 0 if sentido == "ida" else 1,
        })
        for i, (stop, seg, tp) in enumerate(paradas, start=1):
            stop_times.append({
                "trip_id": trip_id, "arrival_time": hhmm(seg), "departure_time": hhmm(seg),
                "stop_id": stop, "stop_sequence": i, "timepoint": tp,
            })

    ymd = lambda d: d.strftime("%Y%m%d")
    calendar = [
        dict(service_id=s, monday=m[0], tuesday=m[1], wednesday=m[2], thursday=m[3], friday=m[4],
             saturday=m[5], sunday=m[6], start_date=ymd(desde), end_date=ymd(hasta))
        for s, m in servicios.items()
    ]
    # feriados: corren los servicios de domingo y no los del día de semana
    calendar_dates = []
    for f in feriados:
        wd = f.weekday()
        if wd == 6:
            continue
        for s, m in servicios.items():
            if m[wd] and not m[6]:
                calendar_dates.append(dict(service_id=s, date=ymd(f), exception_type=2))
            if m[6] and not m[wd]:
                calendar_dates.append(dict(service_id=s, date=ymd(f), exception_type=1))

    archivos = {
        "agency.txt": csv_bytes(list(AGENCIA), [AGENCIA]),
        "routes.txt": csv_bytes(
            ["route_id", "agency_id", "route_short_name", "route_long_name", "route_type", "route_color", "route_text_color"],
            [dict(route_id=ruta_id, agency_id=AGENCIA["agency_id"], route_short_name=linea["nombre_corto"],
                  route_long_name=linea["nombre"], route_type=2, route_color=linea.get("color", "0A6FC2"),
                  route_text_color="FFFFFF")]),
        "stops.txt": csv_bytes(
            ["stop_id", "stop_name", "stop_lat", "stop_lon"],
            [dict(stop_id=e["stop_id"], stop_name=e["nombre"], stop_lat=e["lat"], stop_lon=e["lon"]) for e in estaciones]),
        "trips.txt": csv_bytes(list(trips[0]), trips),
        "stop_times.txt": csv_bytes(list(stop_times[0]), stop_times),
        "calendar.txt": csv_bytes(list(calendar[0]), calendar),
        "feed_info.txt": csv_bytes(
            ["feed_publisher_name", "feed_publisher_url", "feed_lang", "feed_start_date", "feed_end_date", "feed_version"],
            [dict(feed_publisher_name="Simulador de trenes (datos no oficiales)", feed_publisher_url=linea["url_proyecto"],
                  feed_lang="es", feed_start_date=ymd(desde), feed_end_date=ymd(hasta), feed_version=f"{ruta_id}-{temp}")]),
    }
    if calendar_dates:
        archivos["calendar_dates.txt"] = csv_bytes(["service_id", "date", "exception_type"], calendar_dates)

    SALIDA.mkdir(exist_ok=True)
    destino = SALIDA / f"{ruta_id}-{temp}.zip"
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, datos in archivos.items():
            # fecha fija: el mismo horario genera siempre el mismo .zip (lo verifica CI)
            info = zipfile.ZipInfo(nombre, date_time=(2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, datos)
    est = sum(1 for s in stop_times if s["timepoint"] == 0)
    print(f"{destino.name}: {len(trips)} trenes, {len(stop_times)} paradas ({est} estimadas), "
          f"{len(servicios)} servicios, {len(feriados)} feriados")


def main(args):
    for linea_dir in sorted(p for p in LINEAS.iterdir() if p.is_dir()):
        if args and linea_dir.name != args[0]:
            continue
        for temp_dir in sorted((linea_dir / "temporadas").iterdir()):
            if len(args) > 1 and temp_dir.name != args[1]:
                continue
            construir(linea_dir, temp_dir)


if __name__ == "__main__":
    main(sys.argv[1:])
