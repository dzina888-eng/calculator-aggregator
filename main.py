import sys
sys.path.insert(0, 'modules/ui')
sys.path.insert(0, 'modules/calculator')
sys.path.insert(0, 'modules/storage')

import ui
import calculator
import storage

def main():
    print("=== Калькулятор ===")
op, a, b = ui.run()
result = calculator.calculate(op, a, b)
 if result[1]: 
 ui.show_result(result[1])
    else:
        ui.show_result(result)
storage.log_operation(op, a, b, result)
    
 print("\n--- История операций ---")
    for line in storage.get_history():
        print(line.strip())

if __name__ == "__main__":
    main()
