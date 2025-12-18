
from helpers.helpers import measure_time, save_results, create_print_line, AlgorithmType
from helpers.find_functions import find_coins_greedy, find_min_coins, AVAILABLE_COINS

def main():
    print("Available coins: ", AVAILABLE_COINS)
    results_list = []
    while True:
        try:
            user_input = input("Enter needed amount or type 'exit' to quit: ")
            if user_input.lower() == 'exit':
                save_results(results_list)
                break
            
            amount = int(user_input)
            if amount < 0:
                raise ValueError("Amount must be a non-negative number.")
        
            coins_used_greedy, elapsed_time_greedy = measure_time(find_coins_greedy, amount)
            print_result_greedy = create_print_line(AlgorithmType.GREEDY, amount, coins_used_greedy, elapsed_time_greedy)
            print(print_result_greedy.strip())
        
            coins_used_dynamic, elapsed_time_dynamic = measure_time(find_min_coins, amount)
            print_result_dynamic = create_print_line(AlgorithmType.DYNAMIC, amount, coins_used_dynamic, elapsed_time_dynamic)
            print(print_result_dynamic.strip())
            
            results_list.append(print_result_greedy)
            results_list.append(print_result_dynamic)
        except Exception as e:
            print(f"Error happened: {e}")

if __name__ == "__main__":
    main()