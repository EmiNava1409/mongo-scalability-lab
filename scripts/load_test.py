import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

# Endpoint del balanceador nginx
URL = "http://localhost/request"

TOTAL_REQUESTS = 100       # Cantidad total de solicitudes
CONCURRENCY = 20           # Número de solicitudes simultáneas

def make_request(session, i):
    start = time.time()
    try:
        resp = session.get(URL, timeout=5)
        elapsed = time.time() - start
        return {
            "ok": resp.status_code == 200,
            "time": elapsed,
            "status": resp.status_code
        }
    except Exception:
        elapsed = time.time() - start
        return {
            "ok": False,
            "time": elapsed,
            "status": None
        }

def run_load_test():
    times = []
    successes = 0
    failures = 0

    print(f"\nIniciando prueba de carga con {TOTAL_REQUESTS} peticiones…")
    print(f"Concurrencia: {CONCURRENCY}")
    print("Probando endpoint:", URL, "\n")

    with requests.Session() as session:
        with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
            futures = [executor.submit(make_request, session, i)
                       for i in range(TOTAL_REQUESTS)]

            for f in as_completed(futures):
                result = f.result()
                times.append(result["time"])
                if result["ok"]:
                    successes += 1
                else:
                    failures += 1

    # Cálculos
    avg_time = sum(times) / len(times) if times else 0
    min_time = min(times) if times else 0
    max_time = max(times) if times else 0

    # Resultados
    print("----- RESULTADOS DE LA PRUEBA -----")
    print(f"Total de peticiones: {TOTAL_REQUESTS}")
    print(f"Éxitos: {successes}")
    print(f"Fallos: {failures}")
    print(f"Tiempo medio: {avg_time:.4f} segundos")
    print(f"Tiempo mínimo: {min_time:.4f} segundos")
    print(f"Tiempo máximo: {max_time:.4f} segundos")
    print("-----------------------------------\n")

if __name__ == "__main__":
    run_load_test()