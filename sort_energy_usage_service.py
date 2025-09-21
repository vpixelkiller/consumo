import requests

URL = "https://datos.comunidad.madrid/dataset/2a7d39b0-7dfb-43eb-a41c-37f3221020dd/resource/15cce9d0-dab7-4a85-9a32-12df7f688e7c/download/viviendas-por-intensidad-de-uso-a-partir-del-consumo-electrico.json"
MAX_CONSUMERS = 3

def get_usage_data(url):
    try:
        response = requests.get(url)
        return response.json()['data']
    except requests.exceptions.RequestException as e:
        print(f"HTTP error occurred: {e}")
    except (ValueError, KeyError) as e:
        print(f"Error parsing JSON data: {e}")

def order_by_energy_usage(data):
    if data is None:
        raise AttributeError("Data is None")
    try:
        sorted_elements = sorted(data, key=lambda x: int(x.get('Valor')))
        reverse_sorted_elements = list(reversed(sorted_elements))
        highest_consumers = reverse_sorted_elements[:MAX_CONSUMERS]

        return highest_consumers
    except (TypeError, KeyError, AttributeError) as e:
        print(f"Error sorting data: {e}")

def parse_human_readable(consumption):
    try:
        for consumer in consumption:
            print(f"For user: {consumer['Concepto']} the consumption is {consumer['Valor']} kWh ({consumer['Estado dato']} data) in {consumer['Año'] }")
        return consumption
    except (TypeError, KeyError) as e:
        print(f"Error parsing consumption: {e}")
        return consumption

if __name__ == "__main__":
    usage_by_consumer = get_usage_data(URL)
    if usage_by_consumer:
        sorted_data = order_by_energy_usage(usage_by_consumer)

        parse_human_readable(sorted_data)
    
