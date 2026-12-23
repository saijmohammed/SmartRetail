"""Envoi de transactions simulées vers la SOURCE Eventstream (protocole Event Hub).

Aucun secret n'est enregistré. L'option --dry-run ne contacte aucun service.
Avec --catalog, les familles et produits proviennent du vrai fichier items.csv.
Les ventes et heures sont toujours simulées : ce ne sont pas des ventes réelles.
"""
import argparse
import csv
import json
import random
import sys
import time
import uuid
from datetime import datetime, timezone
from getpass import getpass
from pathlib import Path

DEMO = [(105574, 'GROCERY I')]  # couple de démonstration non vérifié


def load_catalog(folder):
    """Retourne des couples item/famille et les magasins valides du catalogue."""
    if folder is None:
        return DEMO, [12]
    with (folder / 'items.csv').open(encoding='utf-8-sig', newline='') as f:
        items = [(int(r['item_nbr']), r['family'].strip()) for r in csv.DictReader(f) if r['family'].strip()]
    with (folder / 'stores.csv').open(encoding='utf-8-sig', newline='') as f:
        stores = [int(r['store_nbr']) for r in csv.DictReader(f)]
    if not items or not stores:
        raise ValueError('Catalogue vide.')
    return items, stores


def make_event(items, stores, rng):
    item, family = rng.choice(items)
    return {
        'transaction_id': str(uuid.uuid4()),
        'event_time': datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z'),
        'store_nbr': rng.choice(stores), 'item_nbr': item, 'family': family,
        'unit_sales': float(rng.randint(1, 8)), 'onpromotion': rng.random() < 0.2,
        'event_type': 'SALE', 'is_simulated': True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--catalog', type=Path, help='Dossier avec items.csv et stores.csv')
    parser.add_argument('--dry-run', action='store_true', help='Affiche 5 exemples sans réseau')
    parser.add_argument('--batch-size', type=int, default=5)
    parser.add_argument('--interval', type=float, default=2)
    parser.add_argument('--batches', type=int, default=0, help='0 = continu, Ctrl+C pour arrêter')
    args = parser.parse_args()
    if not 1 <= args.batch_size <= 100 or args.interval < 0.2 or args.batches < 0:
        parser.error('Taille de lot : 1–100 ; intervalle >= 0.2 ; lots >= 0.')
    try:
        items, stores = load_catalog(args.catalog)
    except (OSError, ValueError, KeyError) as e:
        print(f'Catalogue invalide : {type(e).__name__}. Vérifiez items.csv et stores.csv.', file=sys.stderr)
        return 2
    rng = random.Random()
    print(f'SMART RETAIL | {len(items)} produit(s), {len(set(stores))} magasin(s) | VENTES SIMULÉES')
    if args.dry_run:
        for _ in range(5):
            print(json.dumps(make_event(items, stores, rng), ensure_ascii=False))
        return 0
    try:
        from azure.eventhub import EventHubProducerClient, EventData, TransportType
    except ImportError:
        print('Installez la dépendance : python -m pip install -r streaming/requirements.txt')
        return 2
    connection = getpass('Collez la chaîne de connexion Event Hub de la SOURCE (saisie masquée) : ').strip()
    if not connection.startswith('Endpoint=sb://') or 'SharedAccessKey=' not in connection:
        print('Chaîne invalide : copiez la chaîne complète pour la clé primaire, pas la clé seule.')
        return 2
    if 'EntityPath=' not in connection:
        hub = input('Nom Event Hub exact (dans Fabric) : ').strip()
        if not hub or ';' in hub:
            print('Nom Event Hub invalide.')
            return 2
        connection = connection.rstrip(';') + ';EntityPath=' + hub
    sent = 0
    batches = 0
    try:
        with EventHubProducerClient.from_connection_string(connection, transport_type=TransportType.AmqpOverWebsocket) as producer:
            print('Envoi en cours. Ctrl+C pour arrêter.', flush=True)
            while not args.batches or batches < args.batches:
                batch = producer.create_batch()
                for _ in range(args.batch_size):
                    batch.add(EventData(json.dumps(make_event(items, stores, rng), ensure_ascii=False)))
                producer.send_batch(batch)
                sent += args.batch_size
                batches += 1
                print(f'{datetime.now():%H:%M:%S} | {sent} événements envoyés', flush=True)
                if not args.batches or batches < args.batches:
                    time.sleep(args.interval)
    except KeyboardInterrupt:
        print('\nArrêt demandé.')
    except Exception as e:
        # Ne pas divulguer la chaîne de connexion via une exception SDK.
        print(f'Échec de connexion/envoi ({type(e).__name__}). Vérifiez la chaîne, les droits Send et le réseau.')
        print(f'Envois confirmés avant erreur : {sent}')
        return 1
    print(f'Total envoyé : {sent}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
