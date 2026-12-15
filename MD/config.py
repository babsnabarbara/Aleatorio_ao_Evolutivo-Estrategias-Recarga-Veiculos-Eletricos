"""
Configuração central do projeto.

Paths são ancorados na localização deste arquivo (não no cwd de onde o script
é chamado) — isso resolve o problema do código antigo, onde cada arquivo
assumia uma profundidade diferente ("../input", "../../input",
"../../../input") dependendo de quem o executava.

Estrutura real no disco (confirmada em TCC/):

    TCC/
    ├── input/                      -> INPUT_DIR
    ├── output/                     -> OUTPUT_DIR
    └── MD/                         -> MD_ROOT (onde este config.py mora)
"""
from __future__ import annotations

from pathlib import Path

MD_ROOT = Path(__file__).resolve().parent
TCC_ROOT = MD_ROOT.parent

INPUT_DIR = TCC_ROOT / "input"
OUTPUT_DIR = TCC_ROOT / "output"

NET_FILE = INPUT_DIR / "cologne.net.xml"
TRIPS_FILE = INPUT_DIR / "cologne6to8.trips.xml"
ELECTRIC_VEHICLE_TYPE_FILE = INPUT_DIR / "electric_vehicle.xml"
MOST_VISITED_FILE = INPUT_DIR / "mostVisited.xml"
TOP_VISITED_PER_REGION = 100
MOST_VISITED_EDGES_FILE = INPUT_DIR / "mostVisitedEdges.xml"
LANDMARK_DISTANCES_FILE = INPUT_DIR / "cologne_landmark_distances.txt"

LANES_IN_EACH_QUADRANT_DIR = INPUT_DIR / "lanesInEachQuadrant"
MOST_VISITED_LANES_IN_EACH_QUADRANT_DIR = INPUT_DIR / "mostVisitedLanesInEachQuadrant"


def genetic_result_file(cs_amount: int, seed: int) -> Path:
    """input/exhaustive_genetic<cs_amount>/resultado_final_k<cs_amount>_seed<seed>.json
    -- resultado pré-computado do algoritmo genético (rodado fora deste
    pipeline), consumido por station_strategies/genetic_strategy.py."""
    return (
        INPUT_DIR
        / f"exhaustive_genetic{cs_amount}"
        / f"resultado_final_k{cs_amount}_seed{seed}.json"
    )

APPROACHES = ("random", "pseudorandom", "greedy", "greedyvoronoi", "genetic", "geneticpure")

MINUTES_RECHARGING = (10, 20, 40, 60)
STATIONS_AMOUNTS = (9, 16, 25, 36, 49)
PERCENTAGES = (5, 10, 15, 20, 25, 30)
REPETITIONS = tuple(range(1, 6))

GENETIC_SEEDS = (42, 123, 555, 777, 2024)

DEFAULT_VEHICLES = 8000
DEFAULT_MAX_VEHICLES_PER_CS = 6

DEFAULT_MAX_SIMULATION_HOURS = 24.0
TIME_TO_TELEPORT_S = 300
USE_STUCK_MONITOR = False
STUCK_CHECK_INTERVAL_S = 60
STUCK_LIMIT_S = 300
QUEUE_BEFORE_STATION = True
PARKING_ZONE_HALF_M = 6.0
QUEUE_GAP_M = 10.0

ROUTING_THREADS = 4

SIM_BEGIN_TIME_S = 21600



def experiment_folder(approach: str, minutes: int, percentage: int, cs_amount: int) -> Path:
    """
    output/<approach>/<minutes>min/<percentage>percentage<cs>cs/

    Equivalente ao antigo functions.createExperimentFolder(args), mas com o
    nível de "min" adicionado e sem side-effect (não cria a pasta — quem
    chama decide quando materializar no disco).
    """
    return (
        OUTPUT_DIR
        / approach
        / f"{minutes}min"
        / f"{percentage}percentage{cs_amount}cs"
    )


def selected_lanes_dir(folder: Path) -> Path:
    return folder / "selectedLanes"


def sorted_cars_dir(folder: Path, vehicles: int) -> Path:
    return folder / f"sortedCars-{vehicles}"


def reports_dir(folder: Path) -> Path:
    return folder / "reports"


def jobs_dir(approach: str) -> Path:
    """Onde ficam os manifestos de cada job (para reexecução manual)."""
    return OUTPUT_DIR / approach / "jobs"


def voronoi_stations_dir() -> Path:
    """output/greedyvoronoi/voronoiStations/ -- mesma pasta que já existe
    hoje, usada pelo approach greedyvoronoi para os diagramas/flags de
    diagnóstico do sorteio de regiões."""
    return OUTPUT_DIR / "greedyvoronoi" / "voronoiStations"


def station_seed_registry_file(approach: str) -> Path:
    """
    Registro de SEEDS DE ESTAÇÃO -- uma por (approach, repetition) só,
    representando "uma evolução da cidade" (não varia com cs_amount,
    percentage nem minutes). Separado do registro de seeds de trips
    (abaixo) de propósito: a posição das estações não deveria depender de
    quantos veículos recarregam nem de quanto tempo demora a recarga.
    """
    return OUTPUT_DIR / approach / "seeds_stations_registry.json"


def trip_seed_registry_file(approach: str) -> Path:
    """
    Registro de SEEDS DE SORTEIO DE TRIPS -- por (approach, percentage,
    repetition). Independente da seed de estação: qual % de veículos
    recarrega não deveria influenciar onde as estações foram colocadas, e
    vice-versa.
    """
    return OUTPUT_DIR / "seeds_trips_registry.json"


def station_evolution_dir(approach: str, repetition: int) -> Path:
    """
    Onde fica a seleção de estações de UMA seed (repetition) de UM
    approach -- independente de percentage/minutes, já que a posição das
    estações não varia com esses dois parâmetros.

        output/<approach>/stations_evolution/seed_<repetition>/<cs>stations.xml

    Cada arquivo contém a seleção completa daquele cs_amount, calculada e
    cacheada uma única vez (ver station_strategies/evolution.py) -- não
    reaproveitada entre cs_amounts diferentes (cada um sorteia do zero, de
    forma independente; não existe mais crescimento incremental entre
    tamanhos de estação em nenhum dos 5 approaches). O cache serve só para
    não recalcular a MESMA seleção toda vez que uma combinação diferente
    de minutes/percentage passar pela mesma (approach, repetition,
    cs_amount).
    """
    return OUTPUT_DIR / approach / "stations_evolution" / f"seed_{repetition}"
