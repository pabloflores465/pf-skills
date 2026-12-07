#!/usr/bin/env python3
"""VLSM addressing table for the business case (Markdown), calculated, never by hand
[IP Technology 03-05; Telecommunications Networks].

Usage:
  python3 -I vlsm_table.py 10.20.0.0/22 "Cashiers (VLAN 20):120,Guest Wi-Fi (VLAN 60):200,Servers (VLAN 10):30,IoT (VLAN 40):60,Management (VLAN 99):10,WAN link:2"
  python3 -I vlsm_table.py 10.20.0.0/22 subnets.json      ← [{"nombre": "...", "hosts": 120, "vlan": 20}]

Assigns from the largest subnet to the smallest (VLSM), with the smallest prefix that covers the requested
hosts plus network and broadcast. Prints the ready-to-paste table and the block usage summary.
"""
import ipaddress, json, sys
from pathlib import Path


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    base = ipaddress.ip_network(sys.argv[1], strict=False)
    arg = sys.argv[2]
    if arg.endswith(".json") and Path(arg).exists():
        subredes = json.loads(Path(arg).read_text(encoding="utf-8"))
    else:
        subredes = [{"nombre": x.rsplit(":", 1)[0].strip(), "hosts": int(x.rsplit(":", 1)[1])} for x in arg.split(",") if x.strip()]
    cursor, fin, filas = int(base.network_address), int(base.broadcast_address) + 1, []
    for s in sorted(subredes, key=lambda s: -s["hosts"]):
        p = 30
        while p > 0 and 2 ** (32 - p) - 2 < s["hosts"]:
            p -= 1
        tam = 2 ** (32 - p)
        ini = -(-cursor // tam) * tam
        if ini + tam > fin:
            sys.exit(f"\"{s['nombre']}\" ({s['hosts']} hosts, /{p}) does not fit in {base}: use a larger block")
        red = ipaddress.ip_network(f"{ipaddress.ip_address(ini)}/{p}")
        hosts = list(red.hosts()) if p < 31 else list(red)
        filas.append((s, red, hosts))
        cursor = ini + tam
    print(f"Tabla: Direccionamiento VLSM del bloque {base}\n")
    print("| Subred | VLAN | Hosts pedidos | Red | Máscara | Primer host (puerta de enlace) | Último host | Broadcast | Hosts útiles |")
    print("|---|--:|--:|---|---|---|---|---|--:|")
    for s, red, hosts in filas:
        print(f"| {s['nombre']} | {s.get('vlan', '—')} | {s['hosts']} | {red} | {red.netmask} | {hosts[0]} | {hosts[-1]} | {red.broadcast_address} | {len(hosts)} |")
    usado = sum(r.num_addresses for _, r, _ in filas)
    print(f"\nNota: Se asignó de la subred más grande a la más chica. Uso del bloque: {usado} de {base.num_addresses} direcciones "
          f"({usado / base.num_addresses * 100:.1f} %); quedan libres desde {ipaddress.ip_address(cursor)} para crecer.")


if __name__ == "__main__":
    main()
