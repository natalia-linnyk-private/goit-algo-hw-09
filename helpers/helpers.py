import timeit
from enum import Enum

class AlgorithmType(Enum):
    GREEDY = "Greedy"
    DYNAMIC = "Dynamic"

def measure_time(find_function, amount: int) -> tuple:
    start_time = timeit.default_timer()
    search_result = find_function(amount)
    end_time = (timeit.default_timer() - start_time) * 1000  # Convert to milliseconds
    return search_result, end_time

def save_results(lines):
    if len(lines) == 0:
        return
    with open('measurements_result.txt', 'w', encoding='utf-8') as file:
        file.writelines(lines)

def create_print_line(algorithm_type: AlgorithmType, amount: int, coins_used: dict, elapsed_time: float) -> str:
    return f"{algorithm_type.value} algo: Amount: {amount}, Coins: {coins_used}, Time: {elapsed_time:.2f} ms\n"